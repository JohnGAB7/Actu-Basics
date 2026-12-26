import yaml
from outils.publication import robot, youtube as yt


class Faux:
    supprimees = []

    def __init__(self, compte):
        pass

    def titre_de(self, vid):
        return {"a": "Ancienne A", "b": "Autre titre"}.get(vid)

    def supprimer(self, vid):
        Faux.supprimees.append(vid)


def test_supprime_seulement_si_titre_identique(tmp_path, monkeypatch):
    monkeypatch.setattr(yt, "YouTube", Faux)
    monkeypatch.setattr(robot, "ecrire_resume", lambda t: None)
    f = tmp_path / "s.yaml"
    f.write_text(yaml.safe_dump({"garder": ["k"], "videos": [
        {"compte": "youtube_fr", "id": "a", "titre": "Ancienne A"},
        {"compte": "youtube_fr", "id": "b", "titre": "Ancienne B"},
        {"compte": "youtube_fr", "id": "k", "titre": "Manga"},
        {"compte": "youtube_fr", "id": "z", "titre": "Disparue"}]}, allow_unicode=True))
    Faux.supprimees = []
    assert robot.cmd_supprimer(str(f), essai=True) == 1   # b : titre différent
    assert Faux.supprimees == []
    assert robot.cmd_supprimer(str(f), essai=False) == 1
    assert Faux.supprimees == ["a"]


def test_reprogrammer_au_lieu_de_supprimer(tmp_path, monkeypatch):
    appels = []

    class F(Faux):
        def reprogrammer(self, vid, quand):
            appels.append((vid, quand))

    monkeypatch.setattr(yt, "YouTube", F)
    monkeypatch.setattr(robot, "ecrire_resume", lambda t: None)
    f = tmp_path / "r.yaml"
    f.write_text(yaml.safe_dump({"videos": [
        {"compte": "youtube_anglais", "id": "a", "titre": "Ancienne A", "reprogrammer": ""},
        {"compte": "youtube_anglais", "id": "a", "titre": "Ancienne A", "reprogrammer": "2027-01-05T17:00:00Z"}]}))
    Faux.supprimees = []
    assert robot.cmd_supprimer(str(f), essai=True) == 0 and appels == []
    assert robot.cmd_supprimer(str(f), essai=False) == 0
    assert appels == [("a", None), ("a", "2027-01-05T17:00:00Z")] and Faux.supprimees == []


def test_facebook_reprogrammer_envoie_la_date():
    from outils.publication import meta
    envois = []

    class S:
        def post(self, url, timeout, data):
            envois.append((url, data))

            class R:
                status_code = 200
                ok = True
                text = "{}"

                def json(self):
                    return {"success": True}

                def raise_for_status(self):
                    pass
            return R()

    fb = meta.Facebook.__new__(meta.Facebook)
    fb.s, fb.jeton = S(), "j"
    fb.reprogrammer("123", "2026-12-21T16:00:00Z")
    url, data = envois[0]
    assert url.endswith("/123") and data["scheduled_publish_time"] == "1797868800" and data["published"] == "false"


def test_suppressions_planifiees_une_seule_fois(tmp_path, monkeypatch):
    import datetime as dt
    appels = []

    class F(Faux):
        def reprogrammer(self, vid, quand):
            appels.append(vid)

    class GH:
        etat = {}

        def version_etat(self, nom):
            return {"nom": nom}

        def lire_etat(self, v):
            return dict(GH.etat)

        def ecrire_etat(self, v, e):
            GH.etat = dict(e)

    monkeypatch.setattr(yt, "YouTube", F)
    monkeypatch.setattr(robot, "ecrire_resume", lambda t: None)
    s = tmp_path / "s.yaml"
    s.write_text(yaml.safe_dump({"videos": [{"compte": "youtube_fr", "id": "a", "titre": "Ancienne A", "reprogrammer": ""}]}))
    p = tmp_path / "p.yaml"
    p.write_text(yaml.safe_dump({"planifiees": [{"fichier": str(s), "a_partir_de": "2026-12-27T08:05:00Z",
                                                 "jusqu_a": "2026-12-28T13:00:00Z"}]}))
    t = lambda h: dt.datetime(2026, 12, 27, h, tzinfo=dt.timezone.utc)
    robot.QUOTA_YOUTUBE["epuise"] = False
    assert robot.traiter_planifiees(GH(), t(7), False, str(p)) == [] and appels == []   # pas encore
    robot.traiter_planifiees(GH(), t(9), False, str(p))
    robot.traiter_planifiees(GH(), t(10), False, str(p))
    assert appels == ["a"]                                                              # une seule fois
    GH.etat = {}
    robot.QUOTA_YOUTUBE["epuise"] = True
    robot.traiter_planifiees(GH(), t(11), False, str(p))
    assert appels == ["a"] and GH.etat == {}                                            # quota : refait plus tard
    robot.QUOTA_YOUTUBE["epuise"] = False
