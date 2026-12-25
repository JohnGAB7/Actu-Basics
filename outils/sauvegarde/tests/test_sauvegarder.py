import zipfile

import pytest

from outils.sauvegarde.sauvegarder import choisir, classer, controler, morceau, noms_deposes


def art(nom, taille, cree, ident=1, expire=False):
    return {"id": ident, "name": nom, "size_in_bytes": taille * 10**6, "created_at": cree,
            "expires_at": "2027-01-08T00:00:00Z", "expired": expire}


@pytest.mark.parametrize("nom, attendu", [
    ("apercu-681-2026-12-manga-stat-36-non-reponse-calage-fr", ("statistique", "statistique-36-non-reponse-calage-fr")),
    ("shorts-2026-12-manga-math-05-derivee-tangente", ("mathematiques", "mathematiques-05-derivee-tangente-shorts-fr-en")),
    ("n6-livrables-en", ("excel", "excel-niveau-6-en")),
    ("final-4-fr", ("autres", "ancienne-video-finale-4-fr")),
    ("apercu-601-extrait-act12-fr-fr", None),
    ("voix-681-2026-12-manga-stat-36-non-reponse-calage-fr", None),
    ("github-pages", None),
])
def test_classer(nom, attendu):
    assert classer(nom) == attendu


F = "-2026-12-manga-stat-08-quantiles-fr"


def test_garde_le_plus_recent():
    c = choisir([art("apercu-1" + F, 300, "2026-12-24T01:00:00Z"), art("apercu-2" + F, 310, "2026-12-25T01:02:00Z")])
    assert [x[1] for x in c] == ["statistique-08-quantiles-fr-20261225-0102.zip"]


def test_dernier_rendu_partiel_garde_aussi_le_complet():
    c = choisir([art("apercu-1" + F, 300, "2026-12-24T01:00:00Z"), art("apercu-2" + F, 50, "2026-12-25T01:00:00Z")])
    assert sorted(x[2]["size_in_bytes"] for x in c) == [50 * 10**6, 300 * 10**6]


def test_ignore_les_expires():
    assert choisir([art("apercu-1" + F, 300, "2026-12-24T01:00:00Z", expire=True)]) == []


def test_controler_refuse_un_zip_sans_video(tmp_path):
    z = tmp_path / "a.zip"
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("resume.md", "x")
    with pytest.raises(RuntimeError):
        controler(z)


def test_ignore_les_controles_sans_video():
    assert choisir([art("apercu-1" + F, 1, "2026-12-24T01:00:00Z")]) == []


def test_gros_zip_coupe_puis_recolle(tmp_path, monkeypatch):
    monkeypatch.setattr("outils.sauvegarde.sauvegarder.TAILLE_MAX", 10)
    f = tmp_path / "a.zip"
    f.write_bytes(bytes(range(25)))
    noms = noms_deposes("a.zip", 25)
    assert noms == ["a.zip.001", "a.zip.002", "a.zip.003"]
    assert b"".join(open(morceau(f, i)[0], "rb").read() for i in range(3)) == bytes(range(25))
    assert noms_deposes("a.zip", 10) == ["a.zip"]
