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


# ---------- Lot 1 du Parcours probabilités (DEC-135) ----------
FIGURES = builder.RACINE / "site" / "assets" / "figures"


def test_somme_deux_variables_calculs():
    # Uniformes indépendantes sur (0, 1) : F_S(s) = s²/2 si s ≤ 1, 1 − (2 − s)²/2 sinon.
    assert integrale([F(4, 5), -1], 0, F(4, 5)) == F(8, 25) == F(4, 5) ** 2 / 2  # ∫ (0,8 − x) dx = 0,32
    coupee = F(2, 5) + integrale([F(7, 5), -1], F(2, 5), 1)  # 0,4 + ∫_{0,4}^{1} (1,4 − x) dx
    assert coupee == F(41, 50) == 1 - F(3, 5) ** 2 / 2  # 0,82 par les deux chemins
    assert F(2, 5) + (F(7, 5) - F(1, 2)) - (F(14, 25) - F(2, 25)) == coupee  # 0,4 + 0,9 − 0,48
    assert 1 - (2 - F(3, 2)) ** 2 / 2 == F(7, 8)  # exercice : 0,875
    # La convolution est le triangle : aire 1.
    assert integrale([0, 1], 0, 1) + integrale([2, -1], 1, 2) == 1


def test_somme_trois_variables_calculs():
    # Tranche à hauteur z : (1 − z)²/2 = (1 − 2z + z²)/2 ; empilée de 0 à 1 : 1/6.
    assert integrale([F(1, 2), -1, F(1, 2)], 0, 1) == F(1, 6)
    # Exercice : côtés divisés par 2 → volume ÷ 8 ; tranche (1/2 − z)²/2 de 0 à 1/2.
    assert integrale([F(1, 8), F(-1, 2), F(1, 2)], 0, F(1, 2)) == F(1, 48)


def test_min_max_calculs():
    t = F(7, 10)
    assert t * t == F(49, 100)  # F_M(0,7) = 0,49
    assert (1 - F(3, 10)) ** 2 == F(49, 100)  # P(N > 0,3) = 0,49
    assert 1 - (1 - F(3, 10)) ** 2 == F(51, 100)  # exercice : 0,51
    assert integrale([0, 2], 0, 1) == 1 and integrale([2, -2], 0, 1) == 1  # densités 2t et 2(1 − t)


def test_lois_conditionnelles_calculs():
    # f(y | x) = 1/(1 − x) sur (x, 1) : aire 1 ; E[Y | X = x] = (1 + x)/2 ; E[X] = 1/2, E[Y] = 3/4.
    x = F(1, 2)
    assert (1 - x) * (1 / (1 - x)) == 1 and (1 + x) / 2 == F(3, 4)
    assert integrale([0, 0, 6, -6], 0, 1) == F(1, 2)  # E[X] = ∫ x · 6x · (1 − x)
    assert (1 + F(1, 2)) / 2 == integrale([0, 0, 0, 3], 0, 1) == F(3, 4)  # deux chemins pour E[Y]
    y = F(3, 5)
    assert 2 / y ** 2 * y ** 3 / 3 == 2 * y / 3 == F(2, 5)  # exercice : E[X | Y = 0,6] = 0,4


def test_toutes_les_figures_declarees_existent_et_sont_bilingues():
    import re
    declarees = set()
    for lab in ("probabilites", "mathematiques", "statistique", "actuariat"):
        p = yaml.safe_load((builder.RACINE / "contenus" / lab / "parcours.yaml").read_text(encoding="utf-8"))
        for d in p["domaines"]:
            for m in d["modules"]:
                for a in m.get("animations", []):
                    declarees.add(a["figure"])
    assert {"loi-jointe", "somme-deux-variables", "somme-trois-variables", "min-max", "lois-conditionnelles"} <= declarees
    for nom in declarees - {"loi-jointe"}:
        js = (FIGURES / f"{nom}.js").read_text(encoding="utf-8")
        assert f'ABFig.monter("{nom}"' in js
        assert "Actu-Basics Assurance" in js and "Actu-Basics Insurance" in js, nom  # entreprise fictive annoncée
        assert "fictive" in js and "fictional" in js, nom
        assert js.count("{t: ") % 2 == 0 and "\\\\cdot" not in js, nom  # autant d'étapes en FR et EN ; signe ×
        assert re.search(r"exo: \{reponse:", js), nom  # chaque figure finit par un exercice corrigé


def test_domaine_deux_variables_calculs():
    # Area of {x² < y ≤ 1} in both orders, then the exercise between two parabolas.
    vertical = (F(1) - F(1, 3)) - (F(-1) - F(-1, 3))  # [x − x³/3] from −1 to 1
    horizontal = F(4, 3)  # [4/3 × y^(3/2)] from 0 to 1
    assert vertical == horizontal == F(4, 3)
    assert F(2, 3) - F(1, 3) == F(1, 3)
    js = (FIGURES / "domaine-deux-variables.js").read_text(encoding="utf-8")
    assert "reponse: 1 / 3" in js and "fj-square" in js and "fj-line-in" in js  # strict dashed, included solid


def test_riemann_integrale_calculs():
    L = lambda n: F((n - 1) * (2 * n - 1), 6 * n * n)
    R = lambda n: F((n + 1) * (2 * n + 1), 6 * n * n)
    assert L(4) == F(1, 4) * (F(0) + F(1, 16) + F(4, 16) + F(9, 16)) == F(7, 32)
    assert R(4) == F(1, 4) * F(1 + 4 + 9 + 16, 16) == F(15, 32)
    for n in (1, 5, 40):
        assert R(n) == sum(F(k * k, n ** 3) for k in range(1, n + 1))
        assert R(n) - L(n) == F(1, n)
        assert R(n) == F(1, 3) + F(1, 2 * n) + F(1, 6 * n * n)
    assert F(8, 3) - F(1, 3) == F(7, 3)
