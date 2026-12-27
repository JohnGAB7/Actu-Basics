"""Animations interactives du site (JG, 27/12/2026) : la figure « domaine d'une loi jointe » (Parcours probabilités, P16).

Les résultats affichés par la figure sont recalculés ici exactement (fractions), et la page est construite en FR et EN.
"""
from fractions import Fraction as F

import yaml

import tools.construire as builder
import tools.validation_contenus as validation

FIGURE = builder.RACINE / "site" / "assets" / "figures" / "loi-jointe.js"


def primitive(p):
    """Polynôme [a0, a1, …] (a0 + a1·t + …) → sa primitive nulle en 0."""
    return [F(0)] + [F(a) / (k + 1) for k, a in enumerate(p)]


def valeur(p, t):
    return sum(F(a) * F(t) ** k for k, a in enumerate(p))


def integrale(p, a, b):
    q = primitive(p)
    return valeur(q, b) - valeur(q, a)


def test_loi_jointe_calculs_de_la_figure():
    # f(x, y) = 6x sur 0 < x < y < 1 : intégrer en y de x à 1 donne 6x · (1 − x) = 6x − 6x².
    assert integrale([0, 6, -6], 0, 1) == 1
    # P(X + Y < 1), ordre dy dx : y de x à 1 − x, puis x de 0 à 1/2 → 6x · (1 − 2x) = 6x − 12x².
    assert integrale([0, 6, -12], 0, F(1, 2)) == F(1, 4)
    assert 6 * (F(1, 8) - F(1, 12)) == F(1, 4) == 6 * F(1, 24)
    # Ordre dx dy, coupé en y = 1/2 : 3y² puis 3 · (1 − y)² = 3 − 6y + 3y².
    bas, haut = integrale([0, 0, 3], 0, F(1, 2)), integrale([3, -6, 3], F(1, 2), 1)
    assert bas == haut == F(1, 8) and bas + haut == F(1, 4)
    # Les deux erreurs fréquentes citées donnent 1, pas 1/4.
    assert integrale([0, 0, 3], 0, 1) == 1 and integrale([3, -6, 3], 0, 1) == 1
    # Marginales et exercice final : f_Y(y) = 3y², P(Y < 1/2) = 1/8 = 0,125.
    assert integrale([0, 0, 3], 0, F(1, 2)) == F(1, 8)


def test_loi_jointe_textes_et_regles_de_la_charte():
    js = FIGURE.read_text(encoding="utf-8")
    assert "Math.abs(x - 0.125)" in js
    assert js.count("\\\\tfrac14") >= 6  # le résultat 1/4 dans les deux langues, dans les deux ordres et en volume
    assert "\\\\cdot" not in js and "6x × (1 − x)" in js  # signe × entre deux expressions (DEC-120)
    assert "Actu-Basics Assurance" in js and "Actu-Basics Insurance" in js and "fictive" in js and "fictional" in js
    assert js.count("{t: ") == 18  # neuf étapes en FR et en EN
    css = (FIGURE.parent / "figures.css").read_text(encoding="utf-8")
    for couleur in ("#3E7CB1", "#F2B134", "#E66000"):  # rôles des couleurs partagés avec la conception des vidéos
        assert couleur in css
    assert "prefers-reduced-motion" in js


def test_loi_jointe_declaree_sur_le_module_p16():
    p = yaml.safe_load((builder.RACINE / "contenus" / "probabilites" / "parcours.yaml").read_text(encoding="utf-8"))
    m = next(m for d in p["domaines"] for m in d["modules"] if m["id"] == "proba-16")
    assert m["animations"][0]["figure"] == "loi-jointe"
    assert validation._verifier_animations(m["animations"], "P16") == []
    assert validation._verifier_animations([dict(m["animations"][0], figure="absente")], "P16")


def test_loi_jointe_page_construite_en_fr_et_en(tmp_path, monkeypatch):
    builder.choisir_lab("probabilites")
    monkeypatch.setattr(builder, "SORTIE", tmp_path / "site")
    builder.construire()
    for page, mot in (("proba-16/domaine-loi-jointe/index.html", "Animation interactive"),
                      ("en/proba-16/domaine-loi-jointe/index.html", "Interactive animation")):
        html = (tmp_path / "site" / page).read_text(encoding="utf-8")
        assert 'data-figure="loi-jointe"' in html and "assets/figures/loi-jointe.js" in html and mot in html
    module = (tmp_path / "site" / "proba-16" / "index.html").read_text(encoding="utf-8")
    assert 'href="domaine-loi-jointe/index.html"' in module
    assert (tmp_path / "site" / "assets" / "figures" / "figures.css").is_file()
