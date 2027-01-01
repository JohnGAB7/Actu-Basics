import datetime as dt
import hashlib
import json

import pytest
import yaml

from outils.publication import lot as L
from outils.publication import robot

UTC = dt.timezone.utc
VIDEO = b"video-de-test"
SHA = hashlib.sha256(VIDEO).hexdigest()


def manifeste(**autres):
    brut = {
        "lot": "essai-01", "description": "Lot d'essai",
        "fichiers": {"v.mp4": {"sha256": SHA, "octets": len(VIDEO)}},
        "publications": [
            {"id": "yt-fr", "plateforme": "youtube", "compte": "youtube_fr", "quand": "2027-01-02 10:30",
             "titre": "Titre", "description": "Desc", "video": "v.mp4", "langue": "fr"},
            {"id": "ig-fr", "plateforme": "instagram", "compte": "instagram_fr", "quand": "2027-01-05 13:00",
             "legende": "Légende", "video": "v.mp4"},
            {"id": "tt", "plateforme": "tiktok", "compte": "tiktok", "quand": "2027-01-05 13:00",
             "legende": "Légende", "video": "v.mp4"},
        ],
    }
    brut.update(autres)
    return brut


def test_heure_bruxelles_en_utc():
    lot = L.charger(yaml.safe_dump(manifeste(), allow_unicode=True))
    assert lot.publications[0].quand == dt.datetime(2027, 1, 2, 9, 30, tzinfo=UTC)  # hiver : UTC+1


def test_empreinte_change_avec_le_contenu():
    a = L.charger(yaml.safe_dump(manifeste())).empreinte()
    b = manifeste(); b["publications"][0]["titre"] = "Autre"
    assert a != L.charger(yaml.safe_dump(b)).empreinte()
    c = manifeste(); c["fichiers"]["v.mp4"]["sha256"] = "0" * 64
    assert a != L.charger(yaml.safe_dump(c)).empreinte()
    assert a == L.charger(yaml.safe_dump(manifeste())).empreinte()


@pytest.mark.parametrize("modif, message", [
    (lambda b: b["publications"][0].update(titre="x" * 101), "100"),
    (lambda b: b["publications"][0].update(titre="a < b"), "<"),
    (lambda b: b["publications"][1].update(video="absent.mp4"), "absent.mp4"),
    (lambda b: b["publications"][1].update(id="yt-fr"), "double"),
    (lambda b: b["publications"][2].update(plateforme="myspace"), "inconnue"),
    (lambda b: b["publications"][0].update(quand="02/01/2027"), "illisible"),
])
def test_lot_invalide(modif, message):
    b = manifeste(); modif(b)
    with pytest.raises(L.LotInvalide, match=message):
        L.charger(yaml.safe_dump(b))


def test_actions_selon_l_heure():
    lot = L.charger(yaml.safe_dump(manifeste()))
    yt, ig = lot.publications[0], lot.publications[1]
    assert L.action(yt, yt.quand - dt.timedelta(days=200)) == "attendre"
    assert L.action(yt, yt.quand - dt.timedelta(days=3)) == "programmer"
    assert L.action(yt, yt.quand - dt.timedelta(minutes=5)) == "attendre"
    assert L.action(yt, yt.quand + dt.timedelta(minutes=5)) == "publier"
    assert L.action(ig, ig.quand - dt.timedelta(minutes=5)) == "attendre"
    assert L.action(ig, ig.quand + dt.timedelta(minutes=10)) == "publier"
    assert L.action(ig, ig.quand + dt.timedelta(hours=3)) == "manquee"


class FauxGitHub:
    def __init__(self, brut, approuve=True):
        self.texte = yaml.safe_dump(brut, allow_unicode=True)
        self.approuve = approuve
        self.etat = {}
        self.ecritures = 0
        self.version = {"name": "lot-essai-01", "assets": [{"name": "lot.yaml", "id": 1},
                                                           {"name": "v.mp4", "id": 2}]}
        self.empreinte_demandee = None

    def lots(self):
        return [self.version]

    def actif(self, version, nom):
        return next((a for a in version["assets"] if a["name"] == nom), None)

    def lire_actif(self, actif):
        return self.texte.encode()

    def telecharger(self, actif, chemin):
        open(chemin, "wb").write(VIDEO)

    def commenter(self, issue, texte):
        self.commentaires = getattr(self, "commentaires", []) + [(issue, texte)]

    def approbation(self, lot_id, empreinte):
        self.empreinte_demandee = empreinte
        return "https://github.com/run/1" if self.approuve else None

    def lire_etat(self, version):
        return json.loads(json.dumps(self.etat))

    def ecrire_etat(self, version, etat):
        self.etat = json.loads(json.dumps(etat)); self.ecritures += 1


class FauxClient:
    appels = []

    def __init__(self, compte):
        self.compte = compte

    def envoyer(self, p, video, publier_a):
        FauxClient.appels.append(("youtube", self.compte, publier_a)); return {"id": "abc"}

    def reel(self, p, video):
        FauxClient.appels.append(("instagram", self.compte)); return {"id": "ig1", "url": "u"}

    def publier(self, p, video):
        FauxClient.appels.append(("tiktok", self.compte)); return {"id": "t1", "confidentialite": "brouillon"}


FAB = {k: FauxClient for k in ("youtube", "facebook", "facebook_reel", "instagram", "tiktok")}


def test_rien_sans_approbation(monkeypatch):
    gh = FauxGitHub(manifeste(), approuve=False)
    FauxClient.appels = []
    j = robot.traiter_lot(gh, gh.version, dt.datetime(2027, 1, 5, 12, 5, tzinfo=UTC), False, FAB, pauses=set())
    assert FauxClient.appels == [] and gh.ecritures == 0 and "pas approuvé" in j[0]


def test_publie_une_seule_fois_et_respecte_les_audits(monkeypatch):
    monkeypatch.setenv("YOUTUBE_AUDITE", "oui")
    monkeypatch.delenv("TIKTOK_AUDITE", raising=False)
    gh = FauxGitHub(manifeste())
    FauxClient.appels = []
    maintenant = dt.datetime(2026, 12, 30, 9, 0, tzinfo=UTC)
    robot.traiter_lot(gh, gh.version, maintenant, False, FAB, pauses=set())
    assert FauxClient.appels == [("youtube", "youtube_fr", "2027-01-02T09:30:00Z")]
    assert gh.etat["yt-fr"]["statut"] == "programmee"
    apres = dt.datetime(2027, 1, 5, 12, 7, tzinfo=UTC)
    robot.traiter_lot(gh, gh.version, apres, False, FAB, pauses=set())
    robot.traiter_lot(gh, gh.version, apres + dt.timedelta(minutes=15), False, FAB, pauses=set())
    # TikTok avant l'examen : le client dépose un brouillon (tiktok.py), le robot ne le bloque plus
    assert FauxClient.appels[1:] == [("instagram", "instagram_fr"), ("tiktok", "tiktok")]
    assert gh.etat["ig-fr"]["statut"] == "publiee"
    assert gh.etat["tt"]["statut"] == "publiee"
    # la légende du brouillon part en notification à JG
    (issue, texte), = gh.commentaires
    assert issue == robot.ISSUE_LEGENDES and "@JohnGAB7" in texte and "tiktok" in texte


def test_essai_ne_publie_rien(monkeypatch):
    monkeypatch.setenv("YOUTUBE_AUDITE", "oui")
    gh = FauxGitHub(manifeste())
    FauxClient.appels = []
    j = robot.traiter_lot(gh, gh.version, dt.datetime(2026, 12, 30, tzinfo=UTC), True, FAB, pauses=set())
    assert FauxClient.appels == [] and gh.ecritures == 0 and j[0].startswith("[essai]")


def test_fichier_modifie_refuse(monkeypatch):
    monkeypatch.setenv("YOUTUBE_AUDITE", "oui")
    b = manifeste(); b["fichiers"]["v.mp4"]["sha256"] = "1" * 64
    gh = FauxGitHub(b)
    FauxClient.appels = []
    robot.traiter_lot(gh, gh.version, dt.datetime(2026, 12, 30, tzinfo=UTC), False, FAB, pauses=set())
    assert FauxClient.appels == [] and gh.etat["yt-fr"]["statut"] == "erreur"


def test_decoupage_tiktok():
    from outils.publication.tiktok import morceaux, MORCEAU
    assert morceaux(3_000_000) == [(0, 2_999_999)]
    t = 3 * MORCEAU + 123
    m = morceaux(t)
    assert len(m) == 3 and m[-1] == (2 * MORCEAU, t - 1) and m[0] == (0, MORCEAU - 1)


def test_etapes_ratees():
    notes = ["miniature : HttpError 403", "playlist : quota", "autre chose"]
    assert robot.etapes_ratees(notes) == ["miniature", "playlist"]
    assert robot.etapes_ratees([]) == []
    assert robot.etapes_ratees(None) == []


def test_annulations_lues(tmp_path):
    from outils.publication.robot import annulations
    f = tmp_path / "a.yaml"
    f.write_text('annulees:\n  - "lot-x:tiktok-a"\n', encoding="utf-8")
    assert annulations(str(f)) == {"lot-x:tiktok-a"}
    assert annulations(str(tmp_path / "absent.yaml")) == set()


def test_tiktok_depose_bien_avant():
    import datetime as dt
    from zoneinfo import ZoneInfo
    bx = ZoneInfo("Europe/Brussels")
    class P:  # publication minimale
        plateforme = "tiktok"
    matin, soir = P(), P()
    matin.quand = dt.datetime(2026, 12, 20, 11, 30, tzinfo=bx)
    soir.quand = dt.datetime(2026, 12, 20, 17, 30, tzinfo=bx)
    assert L.depot_tiktok(matin.quand).strftime("%H:%M") == "06:30"
    assert L.depot_tiktok(soir.quand).strftime("%H:%M") == "06:30"
    assert L.action(matin, dt.datetime(2026, 12, 20, 6, 0, tzinfo=bx)) == "attendre"
    assert L.action(matin, dt.datetime(2026, 12, 20, 6, 40, tzinfo=bx)) == "publier"
    assert L.action(soir, dt.datetime(2026, 12, 20, 6, 0, tzinfo=bx)) == "attendre"
    assert L.action(soir, dt.datetime(2026, 12, 20, 6, 40, tzinfo=bx)) == "publier"  # JG 30/12 : tout le matin
    # Tous les brouillons du jour sont déposés à 6 h 30 (JG, 30/12/2026).
    assert L.depot_tiktok(dt.datetime(2026, 12, 27, 8, 0, tzinfo=bx)).strftime("%H:%M") == "06:30"
    assert L.depot_tiktok(dt.datetime(2026, 12, 27, 16, 0, tzinfo=bx)).strftime("%H:%M") == "06:30"
    assert L.publication_tiktok(matin.quand).strftime("%H:%M") == "08:00"
    assert L.publication_tiktok(soir.quand).strftime("%H:%M") == "16:00"
    assert L.publication_tiktok(dt.datetime(2026, 12, 27, 20, 0, tzinfo=bx)).strftime("%H:%M") == "20:00"
    assert L.publication_tiktok(dt.datetime(2026, 12, 31, 12, 0, tzinfo=bx)).strftime("%H:%M") == "12:00"  # carrousel du jour (JG 30/12)
    assert L.publication_tiktok(dt.datetime(2026, 12, 31, 19, 0, tzinfo=bx)).strftime("%H:%M") == "19:00"  # rattrapage

    assert L.action(soir, dt.datetime(2026, 12, 20, 19, 0, tzinfo=bx)) == "publier"
    assert L.action(soir, dt.datetime(2026, 12, 20, 20, 0, tzinfo=bx)) == "manquee"


def test_creneaux_dec129():
    import datetime as dt
    from zoneinfo import ZoneInfo
    bx = ZoneInfo("Europe/Brussels")
    f = lambda pl, c, j, h, m=0: L.creneau_dec129(pl, c, dt.datetime(2026, 12, j, h, m, tzinfo=bx)).astimezone(bx).strftime("%d %H:%M")
    assert f("youtube", "youtube_fr", 28, 10) == "28 08:00"
    assert f("youtube", "youtube_en", 28, 21) == "28 16:00"
    assert f("facebook", "facebook_actu_basics", 29, 12, 30) == "29 12:30"  # Facebook suit son lot
    assert f("youtube", "youtube_anglais", 30, 18) == "30 18:00"  # anglais déjà programmé
    assert f("youtube", "youtube_fr", 27, 10) == "27 10:00"  # avant le 28/12 : inchangé
    assert f("youtube", "youtube_humankind", 28, 7) == "28 07:00"  # HumanKind Rising : DEC-127
    assert f("instagram", "instagram_fr", 28, 12, 15) == "28 12:15"


def test_plateformes_en_pause(tmp_path):
    f = tmp_path / "a.yaml"
    f.write_text("plateformes_en_pause: [facebook, instagram]\nannulees: []\n", encoding="utf-8")
    assert robot.plateformes_en_pause(str(f)) == {"facebook", "instagram"}
    assert robot.annulations(str(f)) == set()


def test_lot_story_sans_texte():
    from outils.publication import lot as L
    assert "facebook_story" in L.PLATEFORMES and L.CHAMPS_OBLIGATOIRES["facebook_story"] == ("video",)
    assert "facebook_story" not in L.PROGRAMMABLES  # publiée à l'heure par le robot


def test_quota_ne_bloque_pas_pour_de_bon(monkeypatch):
    monkeypatch.setenv("YOUTUBE_AUDITE", "oui")
    b = manifeste(); b["publications"] = b["publications"][:1]
    gh = FauxGitHub(b)
    envois = []

    class Quota(FauxClient):
        def envoyer(self, p, video, publier_a):
            envois.append(1)
            if len(envois) <= 4:
                raise RuntimeError("403 Client Error [quotaExceeded : quota]")
            return {"id": "ok"}

    fab = dict(FAB, youtube=Quota)
    t = dt.datetime(2026, 12, 30, 9, 0, tzinfo=UTC)
    for k in range(4):  # quatre refus de quota, une heure d'écart : jamais bloqué
        robot.QUOTA_YOUTUBE["epuise"] = False
        robot.traiter_lot(gh, gh.version, t + dt.timedelta(hours=k), False, fab, pauses=set())
        assert gh.etat["yt-fr"]["statut"] == "erreur" and gh.etat["yt-fr"]["essais"] == 0
    robot.QUOTA_YOUTUBE["epuise"] = False
    robot.traiter_lot(gh, gh.version, t + dt.timedelta(hours=3, minutes=15), False, fab, pauses=set())
    assert len(envois) == 4  # moins d'une heure après le dernier refus : on attend
    robot.traiter_lot(gh, gh.version, t + dt.timedelta(hours=4, minutes=5), False, fab, pauses=set())
    assert gh.etat["yt-fr"]["statut"] == "programmee"


def test_short_retenu_sans_sa_video_longue(monkeypatch):
    """Un Short ne sort jamais avant sa vidéo longue (JG, 26/12/2026) : alerte claire, pas de dépôt."""
    monkeypatch.setenv("YOUTUBE_AUDITE", "oui")
    b = manifeste()
    b["publications"][2]["video_longue"] = "essai-01:yt-fr"
    b["publications"][1]["video_longue"] = "autre-lot:yt"
    gh = FauxGitHub(b)
    gh.etat = {"yt-fr": {"statut": "erreur", "erreur": "quotaExceeded", "le": "2027-01-05T12:00:00+00:00"}}
    FauxClient.appels = []
    quand = dt.datetime(2027, 1, 5, 12, 7, tzinfo=UTC)
    j = robot.traiter_lot(gh, gh.version, quand, False, FAB, pauses=set())
    assert ("tiktok", "tiktok") not in FauxClient.appels and ("instagram", "instagram_fr") not in FauxClient.appels
    assert any("ALERTE" in x and "pas encore envoyée" in x for x in j)
    assert any("ALERTE" in x and "pas encore été préparé" in x for x in j)
    assert [i for i, _ in gh.commentaires] == [robot.ISSUE_ALERTES] * 2
    robot.traiter_lot(gh, gh.version, quand + dt.timedelta(minutes=15), False, FAB, pauses=set())
    assert len(gh.commentaires) == 2  # pas d'alerte répétée à chaque passage
    # la vidéo longue est programmée : le Short TikTok part
    gh.etat["yt-fr"] = {"statut": "programmee", "id": "abc"}
    robot.traiter_lot(gh, gh.version, quand + dt.timedelta(minutes=30), False, FAB, pauses=set())
    assert ("tiktok", "tiktok") in FauxClient.appels and gh.etat["tt"]["statut"] == "publiee"


def test_short_retenu_si_video_longue_plus_tard():
    b = manifeste()
    b["publications"][0]["quand"] = "2027-01-06 10:30"
    b["publications"][2]["video_longue"] = "essai-01:yt-fr"
    gh = FauxGitHub(b)
    gh.etat = {"yt-fr": {"statut": "programmee", "id": "abc"}}
    lot = robot.charger_lot(gh, gh.version)
    tt = next(p for p in lot.publications if p.id == "tt")
    assert "après le Short" in robot.probleme_video_longue(gh, tt, {})
    tt.donnees["video_longue"] = "deja_publiee"
    assert robot.probleme_video_longue(gh, tt, {}) is None


def test_brouillon_tiktok_non_livre_part_a_la_main(monkeypatch):
    """28/12/2026 : TikTok garde le brouillon « en traitement ». Le robot envoie la vidéo et la légende
    à JG (version « tiktok-a-publier » et issue des légendes) et ne réessaie pas."""
    monkeypatch.delenv("TIKTOK_AUDITE", raising=False)
    gh = FauxGitHub(manifeste())
    gh.deposes = []
    gh.version_etat = lambda nom: {"name": nom, "assets": [], "html_url": "https://github.com/x/releases"}
    gh.deposer = lambda version, nom, contenu, type_mime="": (
        gh.deposes.append((version["name"], nom, contenu.read())) or {"browser_download_url": "https://dl/" + nom})

    class Bloque(FauxClient):
        def publier(self, p, video):
            FauxClient.appels.append(("tiktok", self.compte))
            raise RuntimeError("TikTok : brouillon toujours en traitement, à vérifier dans l'appli")

    fab = dict(FAB, tiktok=Bloque)
    FauxClient.appels = []
    gh.etat = {"yt-fr": {"statut": "programmee"}, "ig-fr": {"statut": "publiee"}}
    apres = dt.datetime(2027, 1, 5, 12, 7, tzinfo=UTC)
    robot.traiter_lot(gh, gh.version, apres, False, fab, pauses=set())
    robot.traiter_lot(gh, gh.version, apres + dt.timedelta(minutes=30), False, fab, pauses=set())
    assert FauxClient.appels == [("tiktok", "tiktok")]  # un seul essai
    assert gh.etat["tt"]["statut"] == "a_la_main"
    (version, nom, contenu), = gh.deposes
    assert version == robot.VERSION_TIKTOK_MAIN and nom.endswith("-tiktok-tt.mp4") and contenu == VIDEO
    (issue, texte), = gh.commentaires
    assert issue == robot.ISSUE_LEGENDES and "https://dl/" in texte and "Légende" in texte


def test_horaires_remplacent_l_heure_du_manifeste(monkeypatch):
    """28/12/2026 : publication/horaires.yaml change l'heure d'un envoi pas encore parti, sans toucher au manifeste."""
    monkeypatch.setattr(L, "_horaires", {"essai-01:ig-fr": "2027-01-05 08:00"})
    lot = L.charger(yaml.safe_dump(manifeste()))
    ig = next(p for p in lot.publications if p.id == "ig-fr")
    assert ig.quand == dt.datetime(2027, 1, 5, 7, 0, tzinfo=UTC)
    assert lot.empreinte() == L.charger(yaml.safe_dump(manifeste())).empreinte()
    monkeypatch.setattr(L, "_horaires", {})
    assert next(p for p in L.charger(yaml.safe_dump(manifeste())).publications if p.id == "ig-fr").quand.hour == 12


def test_liens_cloudflare_hors_youtube():
    import datetime as _dt
    from outils.publication import lot as _L
    from outils.publication import robot as _R
    leg = ("Leçon : https://johngab7.github.io/Actu-Basics/labs/actuariat/a0/s01/ "
           "https://johngab7.github.io/Actu-Basics-Excel/formules.html "
           "https://johngab7.github.io/JG-s-Learning-English/lessons/a1-002/")
    q = _dt.datetime(2026, 12, 31, 18, tzinfo=_dt.timezone.utc)
    p = _L.Publication("ig", "instagram", "instagram_fr", q, {"legende": leg, "video": "v.mp4"})
    n = _R.avec_liens_cloudflare(p)
    assert n.donnees["legende"] == ("Fiche résumé : https://actu-basics.pages.dev/labs/actuariat/a0/s01/\n"
                                    "Fiche résumé : https://actu-basics.pages.dev/excel-site/formules.html\n"
                                    "Fiche résumé : https://jg-s-learning-english.pages.dev/fiches/lecons/a1-002.pdf")
    assert p.donnees["legende"] == leg  # le manifeste (et son empreinte) ne change pas
    y = _L.Publication("yt", "youtube", "youtube_fr", q, {"description": leg, "video": "v.mp4"})
    assert _R.avec_liens_cloudflare(y).donnees["description"] == leg


def test_liens_vers_les_fiches_resumees():
    import datetime as _dt
    from outils.publication import lot as _L
    from outils.publication import robot as _R
    q = _dt.datetime(2026, 12, 31, 18, tzinfo=_dt.timezone.utc)
    def leg(pid, compte, texte):
        return _R.avec_liens_cloudflare(_L.Publication(pid, "tiktok", compte, q, {"legende": texte})).donnees["legende"]
    assert leg("tiktok-fr-carrousel-act02", "tiktok_fr",
               "x\n📄 Leçon : https://johngab7.github.io/Actu-Basics/labs/actuariat/a1/s01/\ny") == (
        "x\n📄 Fiche résumé : https://actu-basics.pages.dev/fiches/2026-12-manga-act-02-interet-simple-compose-fr.pdf\ny")
    assert leg("tiktok-en-carrousel-act01", "tiktok_en",
               "📄 Lesson: https://johngab7.github.io/Actu-Basics/labs/actuariat/en/a0/s01/") == (
        "📄 Summary sheet: https://actu-basics.pages.dev/fiches/2026-12-manga-act-01-metier-contrat-prime-pure-en.pdf")
    assert leg("tiktok-excel-carrousel-n2-fonctions", "tiktok_excel",
               "📄 Leçons : https://johngab7.github.io/Actu-Basics-Excel/formules.html") == (
        "📄 Fiche résumé : https://actu-basics.pages.dev/excel-site/fiches/niveau-02.html")
    assert leg("tiktok-excel-carrousel-n1-saisie", "tiktok_excel",
               "https://johngab7.github.io/Actu-Basics-Excel/fondations.html").endswith("/fiches/fiche-03.html")
    assert leg("tiktok-anglais-carrousel-a1-016", "tiktok_anglais",
               "📄 Free lesson: https://johngab7.github.io/JG-s-Learning-English/lessons/a1-016/") == (
        "📄 Summary sheet: https://jg-s-learning-english.pages.dev/fiches/lecons/a1-016.pdf")
    # sans fiche connue : la page de la leçon reste
    assert leg("tiktok-fr-inconnu", "tiktok_fr", "https://johngab7.github.io/Actu-Basics/labs/x/") == (
        "https://actu-basics.pages.dev/labs/x/")


def test_carrousel_sur_deux_videos_deux_fiches():
    import datetime as _dt
    from outils.publication import lot as _L
    from outils.publication import robot as _R
    q = _dt.datetime(2027, 1, 2, 11, tzinfo=_dt.timezone.utc)
    p = _L.Publication("tiktok-fr-carrousel-stat04-06", "tiktok", "tiktok_fr", q,
                       {"legende": "a\n📄 Leçon : https://johngab7.github.io/Actu-Basics/labs/statistique/stat-06/s01/\nb"})
    assert _R.avec_liens_cloudflare(p).donnees["legende"] == (
        "a\n📄 Fiche résumé : https://actu-basics.pages.dev/fiches/2026-12-manga-stat-04-outils-calcul-1-fr.pdf"
        "\n📄 Fiche résumé : https://actu-basics.pages.dev/fiches/2026-12-manga-stat-06-frequences-histogrammes-fr.pdf\nb")


def test_fiche_ajoutee_quand_la_legende_na_pas_de_lien():
    t = dt.datetime(2027, 1, 1, 8)
    p = L.Publication("tiktok-anglais-016", "tiktok", "tiktok_anglais", t, {"legende": "Say it.\n#English"})
    assert robot.avec_liens_cloudflare(p).donnees["legende"] == \
        "Say it.\n📄 Summary sheet: https://jg-s-learning-english.pages.dev/fiches/lecons/a1-016.pdf\n#English"
    p = L.Publication("tiktok-excel-n3-4", "tiktok", "tiktok_excel", t, {"legende": "Niveau 3. #Excel"})
    assert robot.avec_liens_cloudflare(p).donnees["legende"].endswith(
        "\n📄 Fiche résumé : https://actu-basics.pages.dev/excel-site/fiches/niveau-03.html")
    p = L.Publication("tiktok-humankind-e02", "tiktok", "tiktok_humankind", t, {"legende": "Texte\n#paix"})
    assert robot.avec_liens_cloudflare(p).donnees["legende"] == "Texte\n#paix"
