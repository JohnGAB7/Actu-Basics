import datetime as dt

from outils.publication import robot, veille
from outils.publication import lot as L
from outils.publication.tests.test_robot import FauxGitHub, manifeste

UTC = dt.timezone.utc
MAINTENANT = dt.datetime(2026, 12, 25, 12, 0, tzinfo=UTC)
SERIE = {"nom": "HKR", "motif": r"humankind-(fb\d+[a-z]?)",
         "comptes": ["youtube_humankind", "facebook_humankind"], "jours_passes": 3, "jours_a_venir": 3}


def pub(episode, plateforme, quand):
    return L.Publication(f"{plateforme}-humankind-{episode}", plateforme, f"{plateforme}_humankind", quand, {})


def lots(*entrees):
    """entrees : (id du lot, publication, statut)"""
    d = {}
    for lot_id, p, statut in entrees:
        lot, etat = d.setdefault(lot_id, (L.Lot(lot_id, {}, []), {}))
        lot.publications.append(p)
        if statut:
            etat[p.id] = {"statut": statut}
    return d


def chercher(d, serie=SERIE, approuves=None, annulees=()):
    return set(veille.problemes(serie, d, set(d) if approuves is None else approuves, set(annulees), MAINTENANT))


def dans(heures):
    return MAINTENANT + dt.timedelta(hours=heures)


def test_episode_absent_de_youtube():  # le cas des épisodes 6 et 7
    d = lots(("a", pub("fb06", "facebook", dans(6)), None))
    assert chercher(d) == {"absent:fb06:youtube_humankind"}
    assert chercher(d, {**SERIE, "exceptions": ["fb06:youtube_humankind"]}) == set()
    d = lots(("a", pub("fb06", "facebook", dans(24 * 10)), None))
    assert chercher(d) == set()  # trop loin pour alerter


def test_annulee_ne_compte_pas_comme_presente():
    d = lots(("a", pub("fb06", "facebook", dans(48)), None), ("b", pub("fb06", "youtube", dans(48)), None))
    assert chercher(d) == set()
    assert chercher(d, annulees=["b:youtube-humankind-fb06"]) == {"absent:fb06:youtube_humankind"}


def test_statuts():
    f = ("a", pub("fb06", "facebook", dans(48)), None)
    y = "b:youtube-humankind-fb06"
    assert chercher(lots(f, ("b", pub("fb06", "youtube", dans(6)), None))) == {f"pas_envoyee:{y}"}
    assert chercher(lots(f, ("b", pub("fb06", "youtube", dans(6)), "programmee"))) == set()
    assert chercher(lots(f, ("b", pub("fb06", "youtube", dans(-6)), "manquee"))) == {f"manquee:{y}"}
    assert chercher(lots(f, ("b", pub("fb06", "youtube", dans(6)), "erreur"))) == {f"erreur:{y}"}
    assert chercher(lots(f, ("b", pub("fb06", "youtube", dans(48)), None)), approuves={"a"}) == {f"non_valide:{y}"}


def test_sortie_manquee_puis_refaite():
    d = lots(("a", pub("fb06", "facebook", dans(-6)), "publiee"), ("b", pub("fb06", "youtube", dans(-6)), "manquee"),
             ("c", pub("fb06", "youtube", dans(24 * 9)), None))
    assert chercher(d) == set()


def test_jour_vide():
    d = lots(("a", pub("fb06", "facebook", dans(24)), None), ("b", pub("fb06", "youtube", dans(48)), None))
    assert chercher(d, {**SERIE, "un_par_jour": True}) == {"vide:2026-12-28"}


class GH:
    def __init__(self):
        self.etat, self.commentaires = {}, []

    def version_etat(self, nom):
        return {"name": nom}

    def lire_etat(self, version):
        return dict(self.etat)

    def ecrire_etat(self, version, etat):
        self.etat = dict(etat)

    def commenter(self, issue, texte):
        self.commentaires.append((issue, texte))


def test_une_alerte_puis_un_rappel_par_jour():
    gh, d = GH(), lots(("a", pub("fb06", "facebook", dans(6)), None))

    def passer(heures, essai=False):
        return veille.surveiller(gh, d, set(d), set(), dans(heures), essai, 88, [SERIE])
    assert passer(0, essai=True) and gh.commentaires == []
    passer(0); passer(1)
    assert len(gh.commentaires) == 1 and "fb06" in gh.commentaires[0][1]
    passer(25)
    assert len(gh.commentaires) == 2


def test_la_veille_ne_bloque_jamais_le_robot(monkeypatch):
    def casse(*a, **k):
        raise RuntimeError("panne")
    monkeypatch.setattr(veille, "surveiller", casse)
    assert robot.cmd_publier(FauxGitHub(manifeste(), approuve=False), False, None, MAINTENANT) == 0


def test_veille_sautee_si_un_lot_est_illisible(monkeypatch):
    appels = []
    monkeypatch.setattr(veille, "surveiller", lambda *a, **k: appels.append(a) or [])
    gh = FauxGitHub(manifeste())
    gh.texte = "lot: ["
    robot.cmd_publier(gh, False, None, MAINTENANT)
    assert appels == []


def test_fichier_versionne():
    s = veille.series()[0]
    assert s["nom"] == "HumanKind Rising" and len(s["comptes"]) == 4
