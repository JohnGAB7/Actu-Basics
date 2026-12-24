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
