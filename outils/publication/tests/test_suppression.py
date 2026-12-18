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
