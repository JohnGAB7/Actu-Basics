"""Pages vectorielles du manga (DEC-059, DEC-061, DEC-062) : type de page `vecto`, données contrôlées sans Manim,
rendu Manim vérifié seulement si Manim est disponible."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "production"))

from lmec.manga import pages  # noqa: E402
from lmec.manga.pages import PageInvalide  # noqa: E402
from lmec.manga.vectoriel import Clip, python_manim, traduire  # noqa: E402
from lmec.manga.vectoriel.catalogue import ANIMATIONS  # noqa: E402

VOIX4 = {"fr": ["Première phrase de la page.", "Deuxième phrase de la page.", "Troisième phrase de la page.",
                "Quatrième phrase de la page."],
         "en": ["First sentence of the page.", "Second sentence of the page.", "Third sentence of the page.",
                "Fourth sentence of the page."]}

EXEMPLES = {
    "axe_tronque": ({"abscisses": ["2024", "2025"], "valeurs": [142, 148], "tronque": {"min": 140, "max": 150, "pas": 2},
                     "vers_zero": {"min": 0, "max": 150, "pas": 25}}, 5),
    "double_echelle": ({"abscisses": ["2021", "2022", "2023"], "gauche": {"valeurs": [10, 12, 14], "min": 10, "max": 15, "pas": 1},
                        "droite": {"valeurs": [200, 210, 230], "min": 150, "max": 250, "pas": 20}}, 3),
    "surface": ({"valeurs": [150, 300], "etiquettes": ["2024", "2025"]}, 3),
    "puissances_10": ({"nombres": ["4500000000", "0.00032"]}, 3),
    "somme": ({"valeurs": [12, 15, 9, 20, 14]}, 4),
    "ecarts_moyenne": ({"valeurs": [12, 15, 9, 20, 14]}, 4),
    "fraction_grille": ({"numerateur": 18, "denominateur": 24}, 4),
    "histogramme": ({"bornes": [0, 10, 20, 30], "effectifs": [4, 9, 5]}, 4),
    "quantiles_rangs": ({"valeurs": [9, 12, 6, 11, 14, 8, 10], "quantiles": [{"ordre": 0.25, "nom": "Q_1"},
                                                                          {"ordre": 0.75, "nom": "Q_3"}]}, 4),
    "quantile_cumule": ({"bornes": [0, 10, 20, 30], "effectifs": [4, 9, 5], "ordre": 0.25, "nom": "Q_1"}, 4),
    "dispersion": ({"valeurs": [6, 7, 8, 9, 10], "glisse": 20, "axe": {"min": 0, "max": 20, "pas": 5}}, 4),
    "boite_moustaches": ({"series": [{"nom": "A", "valeurs": [6, 7, 8, 9, 10]}], "axe": {"min": 0, "max": 20, "pas": 5}}, 4),
    "schema_causal": ({"x": "jus", "y": "coupures", "z": "chaleur"}, 4),
    "facteur_confusion": ({"groupes": [{"nom": "A", "x": [2, 3, 4, 3], "y": [2, 3, 2, 1]}, {"nom": "B", "x": [6, 7, 8, 7], "y": [6, 7, 6, 5]}],
                           "axe_x": {"min": 0, "max": 10, "pas": 2}, "axe_y": {"min": 0, "max": 8, "pas": 2}}, 4),
    "moindres_carres": ({"x": [26, 28, 30, 32, 34], "y": [32, 36, 53, 58, 71], "essai": 2, "axe_pente": {"min": 1, "max": 9, "pas": 1},
                         "axe_x": {"min": 24, "max": 36, "pas": 2}, "axe_y": {"min": 20, "max": 80, "pas": 10}}, 5),
    "droite_prediction": ({"x": [2, 4, 6, 8, 10], "y": [15, 20, 30, 40, 45], "predire": 7,
                           "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 0, "max": 60, "pas": 10}}, 2),
}


def page(animation, donnees, **extra):
    return {"type": "vecto", "titre": {"fr": "ESSAI", "en": "TEST"}, "animation": animation, "donnees": donnees,
            "voix": VOIX4, **extra}


@pytest.mark.parametrize("nom", sorted(ANIMATIONS))
def test_chaque_animation_a_un_exemple_et_un_nombre_d_etapes(nom):
    donnees, n = EXEMPLES[nom]
    assert ANIMATIONS[nom](donnees) == n


@pytest.mark.parametrize("animation,donnees", [
    ("surface", {"valeurs": [150, 450.5], "etiquettes": ["a", "b"]}),
    ("fraction_grille", {"numerateur": 3, "denominateur": 4}),
    ("histogramme", {"bornes": [0, 10, 25], "effectifs": [3, 4]}),
    ("axe_tronque", {"abscisses": ["a", "b"], "valeurs": [100, 160], "tronque": {"min": 140, "max": 150, "pas": 2}}),
    ("somme", {}),
    ("quantiles_rangs", {"valeurs": [1, 2, 3, 4], "quantiles": [{"ordre": 1.2, "nom": "q"}]}),
    ("quantile_cumule", {"bornes": [0, 10, 20], "effectifs": [4, 0], "ordre": 0.5, "nom": "Me"}),
    ("dispersion", {"valeurs": [6, 7, 8, 9], "glisse": 8, "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("boite_moustaches", {"series": [{"nom": "A", "valeurs": [6, 7, 8, 30]}], "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("schema_causal", {"x": "jus", "y": "coupures"}),
    ("moindres_carres", {**EXEMPLES["moindres_carres"][0], "essai": 5}),
    ("moindres_carres", {**EXEMPLES["moindres_carres"][0], "x": [30, 30, 30, 30, 30]}),
    ("droite_prediction", {**EXEMPLES["droite_prediction"][0], "predire": 11}),
    ("droite_prediction", {**EXEMPLES["droite_prediction"][0], "extrapoler": 5}),
])
def test_donnees_incoherentes_refusees(animation, donnees):
    with pytest.raises(PageInvalide):
        ANIMATIONS[animation](donnees)


def test_quantiles_regle_du_cours_et_definition():
    """Règle np (vidéo 8) : valeurs de la fiche, et les deux conditions de la définition formelle."""
    from lmec.manga.vectoriel.catalogue import quantile, rang_quantile
    a = [9, 12, 6, 11, 14, 8, 10, 7, 13, 11, 9]
    b = [1, 2, 3, 5, 8, 10, 12, 15, 17, 18, 19]
    contrats = [9, 14, 4, 20, 12, 7, 30, 15, 6, 23, 10, 18]
    sinistres = [20, 25, 30, 40, 45, 50, 55, 60, 70, 75, 80, 100, 110, 120, 210]
    q = lambda v: [quantile(v, p) for p in (0.25, 0.5, 0.75)]              # noqa: E731
    assert q(a) == [8, 10, 12] and q(b) == [3, 10, 17]
    assert q(contrats) == [8, 13, 19] and q(sinistres) == [40, 60, 100]
    assert q([12, 5, 9, 15, 8, 17, 11]) == [8, 11, 15]
    assert quantile([12, 15, 18, 20, 24, 30, 36, 45, 60, 95], 0.9) == 77.5
    assert rang_quantile(0.1, 30) == (3, 4)                                # 0.1 × 30 = 3 exactement, sans arrondi binaire
    for v in (a, b, contrats, sinistres):
        for p in (0.1, 0.25, 0.5, 0.75, 0.9):
            x = quantile(v, p)
            assert sum(y <= x for y in v) >= p * len(v) - 1e-9 and sum(y >= x for y in v) >= (1 - p) * len(v) - 1e-9


def test_droite_des_moindres_carres():
    """Droites de la vidéo 14, et minimum de la somme des carrés autour de la solution."""
    from lmec.manga.vectoriel.catalogue_liaisons import droite
    for x, y, a, b in (([26, 28, 30, 32, 34], [32, 36, 53, 58, 71], 5, -100), ([2, 4, 6, 8], [11, 15, 21, 29], 3, 4),
                       ([2, 4, 6, 8, 10], [15, 20, 30, 40, 45], 4, 6)):
        assert droite(x, y) == pytest.approx((a, b))
        S = lambda p, q: sum((v - p * u - q) ** 2 for u, v in zip(x, y))   # noqa: E731,B023
        assert all(S(a, b) < S(a + da, b + db) for da in (-0.1, 0, 0.1) for db in (-1, 0, 1) if da or db)


def test_animation_inconnue_refusee():
    with pytest.raises(PageInvalide):
        pages.construire(page("inconnue", {}), "fr")


def test_page_vecto_se_construit_sans_manim_et_cale_les_etapes():
    p = pages.construire(page("somme", EXEMPLES["somme"][0]), "fr")
    clip = next(e.sprite for e in p.elements if isinstance(e.sprite, Clip))
    p.caler([3.0, 3.0, 3.0, 3.0])
    assert len(clip.refs) == 4
    debuts = clip.instants()
    assert debuts == sorted(debuts) and debuts[0] < 3.0 < debuts[1]


def test_nombre_d_instants_controle():
    with pytest.raises(PageInvalide):
        pages.construire(page("somme", EXEMPLES["somme"][0], etapes=[[0, 0], [1, 0]]), "fr")
    with pytest.raises(PageInvalide):
        pages.construire(page("surface", EXEMPLES["surface"][0], etapes=[[0, 0], [1, 0], [9, 0]]), "fr")


def test_textes_traduits_dans_les_donnees():
    d = {"resultat": {"fr": "moyenne", "en": "mean"}, "liste": [{"fr": "a", "en": "b"}], "n": 3}
    assert traduire(d, "en") == {"resultat": "mean", "liste": ["b"], "n": 3}


@pytest.mark.skipif(python_manim() is None, reason="Manim absent (LMEC_MANIM_PYTHON non défini)")
def test_rendu_manim_suit_la_voix(tmp_path, monkeypatch):
    import lmec.manga.vectoriel as V
    from lmec.manga.scene import Rendu
    monkeypatch.setattr(V, "CACHE", tmp_path)
    p = pages.construire(page("fraction_grille", EXEMPLES["fraction_grille"][0]), "fr")
    p.caler([1.5, 1.5, 1.5, 1.5])
    R = Rendu([p])
    debut = R.image(p, 0.05).convert("RGB")
    fin = R.image(p, p.duree - 0.05).convert("RGB")
    assert debut.tobytes() != fin.tobytes()
    clip = next(e.sprite for e in p.elements if isinstance(e.sprite, Clip))
    assert clip.n >= int(p.duree * 24) - 2
