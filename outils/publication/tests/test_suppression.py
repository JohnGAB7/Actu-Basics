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


def test_remplacer_un_lien_sans_supprimer(tmp_path, monkeypatch):
    appels = []

    class F(Faux):
        def remplacer_dans_description(self, vid, de, par, privee_seulement=True):
            appels.append((vid, de, par, privee_seulement))
            return "lien remplacé (1 fois) ; titre, étiquettes, statut et date de sortie inchangés (sans date)"

    monkeypatch.setattr(yt, "YouTube", F)
    monkeypatch.setattr(robot, "ecrire_resume", lambda t: None)
    f = tmp_path / "s.yaml"
    f.write_text(yaml.safe_dump({"videos": [{"compte": "youtube_anglais", "id": "a", "titre": "Ancienne A",
                                             "remplacer": {"de": "https://x.github.io/", "par": "https://x.pages.dev/"}}]}))
    Faux.supprimees = []
    assert robot.cmd_supprimer(str(f), essai=True) == 0 and appels == []
    assert robot.cmd_supprimer(str(f), essai=False) == 0
    assert appels == [("a", "https://x.github.io/", "https://x.pages.dev/", True)] and Faux.supprimees == []
    # « publiques: true » (accord de JG) : les vidéos publiques sont corrigées aussi.
    appels.clear()
    f.write_text(yaml.safe_dump({"publiques": True, "videos": [{"compte": "youtube_anglais", "id": "a", "titre": "Ancienne A",
                                 "remplacer": {"de": "https://x.github.io/", "par": "https://x.pages.dev/"}}]}))
    assert robot.cmd_supprimer(str(f), essai=False) == 0
    assert appels == [("a", "https://x.github.io/", "https://x.pages.dev/", False)]


class _Rep:
    def __init__(self, data):
        self.data = data

    def raise_for_status(self):
        pass

    def json(self):
        return self.data


class _Session:
    def __init__(self, video, casser=None):
        self.video, self.casser, self.puts = video, casser, []

    def get(self, url, params=None, headers=None, timeout=None):
        return _Rep({"items": [self.video]})

    def put(self, url, params=None, headers=None, data=None, timeout=None):
        import json
        corps = json.loads(data)
        self.puts.append((params, corps))
        self.video = {**self.video, "snippet": {**corps["snippet"]}}
        if self.casser:
            self.video["snippet"]["title"] = "cassé"
        return _Rep(self.video)


def _client(video, casser=None):
    c = yt.YouTube.__new__(yt.YouTube)
    c.s = _Session(video, casser)
    c._h = lambda **k: {}
    return c


def test_remplacer_dans_description_ne_touche_que_le_lien():
    v = {"snippet": {"title": "T", "categoryId": "27", "tags": ["a"], "description": "Lien : https://g.io/x\nFin"},
         "status": {"privacyStatus": "private", "publishAt": "2027-01-01T17:00:00Z"}}
    c = _client(v)
    res = c.remplacer_dans_description("id", "https://g.io/", "https://p.dev/")
    assert res.startswith("lien remplacé (1 fois)")
    params, corps = c.s.puts[0]
    assert params == {"part": "snippet"} and "status" not in corps
    assert corps["snippet"] == {"title": "T", "categoryId": "27", "tags": ["a"], "description": "Lien : https://p.dev/x\nFin"}


def test_remplacer_refuse_publique_et_signale_un_ecart():
    pub = {"snippet": {"title": "T", "categoryId": "27", "description": "https://g.io/"}, "status": {"privacyStatus": "public"}}
    c = _client(pub)
    assert c.remplacer_dans_description("id", "https://g.io/", "https://p.dev/").startswith("NON MODIFIÉE")
    assert c.s.puts == []
    priv = {"snippet": {"title": "T", "categoryId": "27", "description": "https://g.io/"}, "status": {"privacyStatus": "private"}}
    assert _client(priv, casser=True).remplacer_dans_description("id", "https://g.io/", "https://p.dev/").startswith("ERREUR : écart")
