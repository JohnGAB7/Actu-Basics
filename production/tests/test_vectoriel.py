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
    "evenements": ({"issues": [1, 2, 3, 4, 5, 6], "A": [2, 4, 6], "B": [4, 5, 6], "operations": ["contraire_A", "inter"]}, 5),
    "deux_des": ({"condition": {"somme": 7}, "contraire": True}, 4),
    "frequence": ({"p": 0.5, "n": 1000}, 4),
    "arbre_choix": ({"niveaux": [{"nom": "a", "options": ["x", "y", "z"]}, {"nom": "b", "options": ["u", "v"]}]}, 3),
    "cases_choix": ({"n": 5, "k": 3, "objets": ["A", "B", "C", "D", "E"], "combinaisons": True}, 5),
    "venn": ({"A": 13, "B": 12, "inter": 3, "prefixe": "card"}, 4),
    "anniversaires": ({"n_max": 60, "marques": [23, 50]}, 4),
    "tableau_croise": ({"lignes": ["F", "G"], "colonnes": ["C", "N"], "effectifs": [[30, 90], [20, 60]],
                        "condition": 0, "cible": 0, "comparer": True}, 4),
    "arbre_proba": ({"groupes": [{"nom": "P", "p": 0.4}, {"nom": "L", "p": 0.35}, {"nom": "T", "p": 0.25}],
                     "evenement": "S", "sachant": [0.05, 0.08, 0.12], "cible": 2}, 5),
    "loi_discrete": ({"valeurs": [-2, 0, 5], "probas": ["1/2", "1/3", "1/6"], "nom": "G"}, 4),
    "binomiale_arbre": ({"n": 3, "p": "1/6", "k": 2}, 4),
    "loi_comptage": ({"loi": "poisson", "lambda": 2, "jusqu_a": 8, "evenement": {"max": 2}}, 3),
    "integrale_double": ({"termes": [[1, 1, 0], [1, 0, 1]], "support": {"x": [0, 1], "bas": [0, 0], "haut": [0, 1]},
                          "region": {"bas": [0, 0], "haut": [-1, 1]}, "evenement": "X+Y\\leq 1"}, 3),
    "ordre": ({"loi": "exponentielle", "lambda": 0.5, "n": 3}, 3),
    "paiement": ({"loi": "exponentielle", "lambda": 0.001, "franchise": 500, "plafond": 3000, "coassurance": 0.8}, 3),
    "fgm": ({"loi": "poisson", "lambda": 2}, 3),
    "repartition": ({"loi": "exponentielle", "lambda": 0.2, "quantile": 0.5}, 3),
    "esperance_totale": ({"groupes": [{"nom": "A", "p": 0.7, "esperance": 0.2, "variance": 0.2},
                                       {"nom": "B", "p": 0.3, "esperance": 1.5, "variance": 1.5}], "variance": True}, 5),
    "somme_iid": ({"loi": "de", "n": [1, 2, 5, 30]}, 5),
    "loi_jointe": ({"x": [0, 1, 2], "y": [0, 1], "p": [[0.3, 0.2], [0.2, 0.1], [0.1, 0.1]], "somme": True}, 4),
    "densite_aire": ({"loi": "exponentielle", "lambda": 0.2, "intervalle": [10, "inf"], "x_max": 25}, 4),
    "portefeuille": ({"contrats": 2000, "probabilite": 3, "cout": 400, "franchise": 50}, 4),
    "croissance": ({"capital": 1000, "taux": 10, "annees": 5}, 4),
    "actualisation": ({"taux": 5, "flux": [[2, 2000], [5, 3000]]}, 4),
    "fractionnement": ({"taux": 6, "frequences": [1, 4, 12]}, 5),
    "perpetuite": ({"montant": 10000, "taux": 5, "annees": 50}, 3),
    "amortissement": ({"capital": 10000, "taux": 6, "annees": 5}, 4),
    "prix_rendement": ({"nominal": 1000, "coupon": 5, "annees": 5, "rendements": [4, 5, 6]}, 4),
    "arbre_bayes": ({"classes": [{"nom": "Jeunes", "court": "J", "poids": 20, "taux": 15},
                                 {"nom": "Autres", "court": "A", "poids": 80, "taux": 5}], "evenement": "sinistre"}, 4),
    "binomiale_poisson": ({"n": 20, "p": 5, "kmax": 5}, 4),
    "mediane_moyenne": ({"valeurs": [8, 12, 15, 10, 15], "aberrante": 60}, 4),
    "grands_nombres": ({"probabilite": 1, "cout": 10000, "n": 10000}, 4),
    "densite_survie": ({"moyenne": 2000, "seuil": 5000, "xmax": 12000,
                        "pareto": {"theta": 4000, "alpha": 3}, "seuil_queue": 20000}, 4),
    "convolution": ({"x": {"loi": "exponentielle", "lambda": 1}, "y": {"loi": "exponentielle", "lambda": 1},
                     "s": [1.5]}, 3),
    "taux_panne": ({"taux": {"type": "lineaire", "a": 0.02, "b": 0.001}, "t": [10, 20]}, 4),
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
    ("portefeuille", {"contrats": 2050, "probabilite": 3, "cout": 400}),
    ("portefeuille", {"contrats": 2000, "probabilite": 3, "cout": 400, "franchise": 400}),
    ("croissance", {"capital": 1000, "taux": 10, "annees": 12}),
    ("croissance", {"capital": 1000, "taux": 40, "annees": 5}),
    ("actualisation", {"taux": 5, "flux": [[5, 3000], [2, 2000]]}),
    ("actualisation", {"taux": 5, "flux": [[12, 3000]]}),
    ("actualisation", {"taux": 5, "flux": [[0, 1], [1, 1], [2, 1], [3, 1], [4, 1], [5, 1]]}),
    ("fractionnement", {"taux": 6, "frequences": [12, 4]}),
    ("fractionnement", {"taux": 6, "frequences": [1, 2, 4, 12, 365]}),
    ("perpetuite", {"montant": 1, "taux": 2.5, "croissance": 3, "annees": 40}),
    ("amortissement", {"capital": 10000, "taux": 6, "annees": 30}),
    ("prix_rendement", {"nominal": 1000, "coupon": 5, "annees": 5, "rendements": [6, 4]}),
    ("axe_tronque", {"abscisses": ["a", "b"], "valeurs": [100, 160], "tronque": {"min": 140, "max": 150, "pas": 2}}),
    ("somme", {}),
    ("evenements", {"issues": [1, 2, 3], "A": [4], "B": [1]}),
    ("evenements", {"issues": [1, 2, 3], "A": [1], "B": [2], "operations": ["difference"]}),
    ("deux_des", {"condition": {"somme": 13}}),
    ("arbre_choix", {"niveaux": [{"options": ["x", "y"]}]}),
    ("arbre_choix", {"niveaux": [{"options": list("abcd")}, {"options": list("abcd")}, {"options": list("ab")}]}),
    ("cases_choix", {"n": 3, "k": 3}),
    ("cases_choix", {"n": 8, "k": 4, "objets": list("ABCDEFGH"), "combinaisons": True}),
    ("cases_choix", {"n": 5, "k": 3, "combinaisons": True}),
    ("venn", {"A": 0.5, "B": 0.4, "inter": 0.6}),
    ("venn", {"A": 0.7, "B": 0.6, "inter": 0.2}),
    ("anniversaires", {"n_max": 60, "marques": [70]}),
    ("tableau_croise", {"lignes": ["F"], "colonnes": ["C", "N"], "effectifs": [[1, 2]], "condition": 0, "cible": 0}),
    ("tableau_croise", {"lignes": ["F", "G"], "colonnes": ["C", "N"], "effectifs": [[0, 0], [1, 2]], "condition": 0, "cible": 0}),
    ("arbre_proba", {"groupes": [{"nom": "A", "p": 0.5}, {"nom": "B", "p": 0.4}], "evenement": "S", "sachant": [0.1, 0.2]}),
    ("arbre_proba", {"groupes": [{"nom": "A", "p": 0.5}, {"nom": "B", "p": 0.5}], "evenement": "S", "sachant": [0.1]}),
    ("arbre_proba", {"groupes": [{"nom": "A", "p": 0.5}, {"nom": "B", "p": 0.5}], "evenement": "S", "sachant": [0, 0]}),
    ("arbre_proba", {"groupes": [{"nom": "A", "p": 0.5}, {"nom": "B", "p": 0.5}], "evenement": "S", "sachant": [0.1, 0.2],
                     "cible": 2}),
    ("loi_discrete", {"valeurs": [0, 1], "probas": [0.5, 0.6]}),
    ("binomiale_arbre", {"n": 5, "p": 0.5, "k": 2}),
    ("binomiale_arbre", {"n": 3, "p": 1, "k": 2}),
    ("binomiale_arbre", {"n": 3, "p": "1/6", "k": 4}),
    ("loi_comptage", {"loi": "normale", "jusqu_a": 5, "evenement": {"max": 2}}),
    ("loi_comptage", {"loi": "geometrique", "p": "1/6", "jusqu_a": 20, "evenement": {"egal": 3}}),
    ("loi_comptage", {"loi": "poisson", "lambda": 2, "jusqu_a": 8, "evenement": {"max": 9}}),
    ("loi_comptage", {"loi": "geometrique", "p": 0.3, "jusqu_a": 6, "evenement": {"egal": 2},
                      "comparer": {"loi": "poisson", "lambda": 2}}),
    ("loi_comptage", {"loi": "binomiale", "n": 5, "p": 0.2, "jusqu_a": 7, "evenement": {"egal": 2}}),
    ("loi_comptage", {"loi": "binomiale_negative", "r": 3, "p": 0.2, "jusqu_a": 2, "evenement": {"egal": 3}}),
    ("loi_comptage", {"loi": "binomiale_negative", "r": 0, "p": 0.2, "jusqu_a": 8, "evenement": {"egal": 3}}),
    ("loi_comptage", {"loi": "hypergeometrique", "N": 20, "K": 4, "n": 5, "jusqu_a": 5, "evenement": {"egal": 1}}),
    ("loi_comptage", {"loi": "hypergeometrique", "N": 20, "K": 25, "n": 5, "jusqu_a": 4, "evenement": {"egal": 1}}),
    ("loi_comptage", {"loi": "binomiale_negative", "r": 2, "p": 0.3, "jusqu_a": 8, "evenement": {"egal": 3},
                      "comparer": {"loi": "poisson", "lambda": 2}}),
    ("densite_aire", {"loi": "normale", "intervalle": [0, 1]}),
    ("loi_jointe", {"x": [0, 1], "y": [0, 1], "p": [[0.5, 0.2], [0.2, 0.2]]}),
    ("somme_iid", {"loi": "de", "n": [5, 2]}),
    ("repartition", {"loi": "exponentielle", "lambda": 0.2, "quantile": 1}),
    ("fgm", {"loi": "exponentielle", "lambda": 0.5, "t_max": 0.5}),
    ("ordre", {"loi": "uniforme", "a": 0, "b": 1, "n": 1}),
    ("ordre", {"loi": "normale", "mu": 0, "sigma": 1, "n": 3}),
    ("paiement", {"loi": "exponentielle", "lambda": 0.001, "franchise": 500, "plafond": 400}),
    ("paiement", {"loi": "exponentielle", "lambda": 0.001, "franchise": 500, "coassurance": 1.5}),
    ("integrale_double", {"termes": [[1, 1, 0]], "support": {"x": [0, 1], "bas": [0, 0], "haut": [0, 1]},
                          "region": {"bas": [0, 0], "haut": [0, 1]}, "evenement": "A"}),
    ("fgm", {"loi": "binomiale", "n": 2.5, "p": 0.3}),
    ("repartition", {"loi": "uniforme", "a": 3, "b": 1, "quantile": 0.5}),
    ("esperance_totale", {"groupes": [{"nom": "A", "p": 0.5, "esperance": 1}, {"nom": "B", "p": 0.4, "esperance": 2}]}),
    ("esperance_totale", {"groupes": [{"nom": "A", "p": 0.5, "esperance": 1}, {"nom": "B", "p": 0.5, "esperance": 2}],
                          "variance": True}),
    ("somme_iid", {"loi": "de", "n": [1, 100]}),
    ("somme_iid", {"loi": {"valeurs": [0, 1], "probas": [0.5, 0.6]}, "n": [1, 10]}),
    ("loi_jointe", {"x": [0, 0], "y": [0, 1], "p": [[0.25, 0.25], [0.25, 0.25]]}),
    ("loi_jointe", {"x": [0, 1], "y": [0, 1], "p": [[0.5, 0.5]]}),
    ("densite_aire", {"loi": "normale", "mu": 0, "sigma": 1, "intervalle": ["-inf", "inf"]}),
    ("densite_aire", {"loi": "pareto", "alpha": 1, "theta": 10, "intervalle": [5, "inf"]}),
    ("densite_aire", {"loi": "gamma", "alpha": 0.5, "theta": 2, "intervalle": [0, 4]}),
    ("densite_aire", {"loi": "beta", "a": 2.5, "b": 3, "intervalle": [0, 0.5]}),
    ("densite_aire", {"loi": "beta", "a": 2, "b": 3, "intervalle": [0.5, "inf"]}),
    ("densite_aire", {"loi": "lognormale", "mu": 1, "sigma": 1, "intervalle": ["-inf", 2]}),
    ("densite_aire", {"loi": "uniforme", "a": 2, "b": 6, "intervalle": [3, "inf"]}),
    ("densite_aire", {"loi": "puissance", "k": 1, "m": 2, "intervalle": [1.5, 0.5]}),
    ("densite_aire", {"loi": "puissance", "k": 1, "m": 2, "intervalle": [0.5, 3]}),
    ("densite_aire", {"loi": "exponentielle", "lambda": -1, "intervalle": [0, 1]}),
    ("loi_discrete", {"valeurs": [1, 0], "probas": [0.5, 0.5]}),
    ("loi_discrete", {"valeurs": [0, 1], "probas": ["1/x", "1/2"]}),
    ("deux_des", {"condition": {"somme": 7, "double": True}}),
    ("frequence", {"p": 1.2, "n": 1000}),
    ("arbre_bayes", {"classes": [{"nom": "J", "court": "J", "poids": 20, "taux": 15},
                                 {"nom": "A", "court": "A", "poids": 70, "taux": 5}], "evenement": "s"}),
    ("arbre_bayes", {"classes": [{"nom": "J", "court": "J", "poids": 100, "taux": 15}], "evenement": "s"}),
    ("binomiale_poisson", {"n": 20, "p": 0}),
    ("binomiale_poisson", {"n": 3, "p": 5, "kmax": 5}),
    ("mediane_moyenne", {"valeurs": [8, 12, 15], "aberrante": 10}),
    ("mediane_moyenne", {"valeurs": [1, 2, 2]}),
    ("densite_survie", {"moyenne": 2000, "seuil": 9000, "xmax": 8000}),
    ("grands_nombres", {"probabilite": 1, "cout": 10000, "n": 5000}),
    ("densite_survie", {"moyenne": 2000, "seuil": 5000, "pareto": {"theta": 4000, "alpha": 1}}),
])
def test_donnees_incoherentes_refusees(animation, donnees):
    with pytest.raises(PageInvalide):
        ANIMATIONS[animation](donnees)


def test_issues_deux_des():
    from lmec.manga.vectoriel.catalogue import issues_deux_des
    assert len(issues_deux_des({"somme": 7})) == 6
    assert len(issues_deux_des({"somme_min": 10})) == 6
    assert len(issues_deux_des({"double": True})) == 6
    assert len(issues_deux_des({"somme_max": 4})) == 6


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


@pytest.mark.parametrize("donnees, etapes", [
    ({"loi": "normale", "mu": 70, "sigma": 10, "intervalle": ["-inf", 85]}, 4),
    ({"loi": "lognormale", "mu": 7, "sigma": 1, "intervalle": [2000, "inf"], "x_max": 8000}, 4),
    ({"loi": "pareto", "alpha": 3, "theta": 2000, "intervalle": [3000, "inf"], "esperance": False}, 3),
])
def test_densites_normale_lognormale_pareto(donnees, etapes):
    assert ANIMATIONS["densite_aire"](donnees) == etapes


def test_loi_comptage_binomiale_negative_et_hypergeometrique():
    """Lois de la vidéo 21 du Parcours probabilités : probabilités et sommes à 1 calculées par la machine."""
    import math
    from lmec.manga.vectoriel import catalogue as ca
    bn0 = {"loi": "binomiale_negative", "r": 3, "p": 0.2, "jusqu_a": 12, "evenement": {"egal": 10}}
    assert ca.loi_comptage(bn0) == 3
    an = pytest.importorskip("lmec.manga.vectoriel.animations")
    bn = {"loi": "binomiale_negative", "r": 3, "p": 0.2, "jusqu_a": 12, "evenement": {"egal": 10}}
    assert ca.loi_comptage(bn) == 3
    assert math.isclose(an._loi_pk(bn, 10), math.comb(9, 2) * 0.2 ** 3 * 0.8 ** 7)
    assert math.isclose(sum(an._loi_pk(bn, k) for k in range(3, 400)), 1.0, rel_tol=1e-9)
    hg = {"loi": "hypergeometrique", "N": 20, "K": 4, "n": 5, "jusqu_a": 4, "evenement": {"egal": 1},
          "comparer": {"loi": "binomiale", "n": 5, "p": 0.2}}
    assert ca.loi_comptage(hg) == 4
    assert math.isclose(an._loi_pk(hg, 1), 4 * 1820 / 15504)
    assert math.isclose(sum(an._loi_pk(hg, k) for k in range(0, 5)), 1.0)


def test_densites_gamma_et_beta():
    """Lois de la vidéo 22 du Parcours probabilités : aire totale 1, aires et espérances exactes."""
    import math
    from lmec.manga.vectoriel import catalogue as ca
    g = {"loi": "gamma", "alpha": 3, "theta": 2, "intervalle": [0, 4]}
    b = {"loi": "beta", "a": 2, "b": 3, "intervalle": [0.5, 1]}
    assert ca.densite_aire(g) == 4 and ca.densite_aire(b) == 4
    an = pytest.importorskip("lmec.manga.vectoriel.animations")
    f, F, _, e = an._densite(g)
    assert math.isclose(F(4), 1 - 5 * math.exp(-2), rel_tol=1e-6) and e == 6
    assert math.isclose(F(1e9), 1.0, rel_tol=1e-6)
    f, F, _, e = an._densite(b)
    assert math.isclose(F(1) - F(0.5), 0.3125, rel_tol=1e-6) and math.isclose(e, 0.4)


def test_convolution():
    """Vidéo 23 du Parcours probabilités : densité d'une somme par convolution, calculée par la machine."""
    import math
    from lmec.manga.vectoriel import catalogue as ca
    u = {"x": {"loi": "uniforme", "a": 0, "b": 1}, "y": {"loi": "uniforme", "a": 0, "b": 1}, "s": [0.6, 1.4],
         "formule": "f_S(s)=s"}
    assert ca.convolution(u) == 4
    for mauvais in ({**u, "s": [2.5]}, {**u, "x": {"loi": "normale"}}, {**u, "s": []},
                    {**u, "y": {"loi": "exponentielle", "lambda": 0}}):
        with pytest.raises(ca.PageInvalide):
            ca.convolution(mauvais)
    an = pytest.importorskip("lmec.manga.vectoriel.animations")
    fx, ax, bx, _ = an._conv_loi(u["x"])
    fy, ay, by, _ = an._conv_loi(u["y"])
    assert math.isclose(an._conv_fs(fx, fy, ax, bx, 0.6, ay=ay, by=by), 0.6, rel_tol=1e-9)
    assert math.isclose(an._conv_fs(fx, fy, ax, bx, 1.4, ay=ay, by=by), 0.6, rel_tol=1e-9)
    e = {"loi": "exponentielle", "lambda": 1}
    fx, ax, bx, _ = an._conv_loi(e)
    assert math.isclose(an._conv_fs(fx, fx, ax, bx, 1.5, by=bx), 1.5 * math.exp(-1.5), rel_tol=1e-6)


def test_taux_panne():
    """Vidéo 25 du Parcours probabilités : taux de panne, taux cumulé et survie S = exp(-H)."""
    import math
    from lmec.manga.vectoriel import catalogue as ca
    lin = {"taux": {"type": "lineaire", "a": 0.02, "b": 0.001}, "t": [10, 20]}
    assert ca.taux_panne(lin) == 4
    assert ca.taux_panne({**lin, "t": [10]}) == 3
    assert ca.taux_cumule(lin["taux"], 10) == pytest.approx(0.25)
    pal = {"type": "paliers", "bornes": [10], "valeurs": [0.01, 0.03]}
    assert ca.taux_cumule(pal, 15) == pytest.approx(0.25)
    assert ca.taux_cumule({"type": "weibull", "tau": 2, "theta": 10}, 5) == pytest.approx(0.25)
    assert math.exp(-ca.taux_cumule({"type": "constante", "lambda": 0.02}, 10)) == pytest.approx(0.8187, abs=1e-4)
    for mauvais in ({**lin, "t": [20, 10]}, {**lin, "t": []}, {**lin, "taux": {"type": "gompertz"}},
                    {**lin, "taux": {"type": "paliers", "bornes": [10], "valeurs": [0.01]}},
                    {**lin, "taux": {"type": "weibull", "tau": 0.5, "theta": 10}}, {**lin, "t": [10, 500]}):
        with pytest.raises(ca.PageInvalide):
            ca.taux_panne(mauvais)
    an = pytest.importorskip("lmec.manga.vectoriel.animations")
    for tx in (lin["taux"], pal, {"type": "weibull", "tau": 2, "theta": 10}, {"type": "constante", "lambda": 0.05}):
        for t in (3.0, 12.0, 25.0):
            assert an._tp_H(tx, t) == pytest.approx(ca.taux_cumule(tx, t))
