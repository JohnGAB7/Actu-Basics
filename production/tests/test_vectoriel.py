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
    "secante_tangente": ({"coefs": [0, 0, 1], "a": 3, "pas": [2, 1, 0.5, 0.1], "variable": "t", "nom": "d",
                          "x": {"min": 0, "max": 6, "pas": 1}, "y": {"min": 0, "max": 30, "pas": 5}}, 4),
    "pente_courbe": ({"coefs": [0, 0, 1], "arrets": [-2, 0, 2], "derivee": "f'(x)=2x", "x": {"min": -3, "max": 3, "pas": 1},
                      "y": {"min": 0, "max": 8, "pas": 2}, "y_pente": {"min": -6, "max": 6, "pas": 2}}, 4),
    "aire_produit": ({}, 4),
    "chaine_facteurs": ({"etiquettes": ["x", "u=3x-1", "y=u^2"], "pas": 0.01, "facteurs": [3, 4], "noms": ["u′(1)", "f\\/′(2)"]}, 4),
    "approximation_tangente": ({"capital": 1000, "annees": 10, "taux": 5, "petit": 0.1, "grand": 3,
                                "x": {"min": 0, "max": 12, "pas": 2}, "y": {"min": 0, "max": 1000, "pas": 200}}, 4),
    "chaine_evolutions": ({"dates": ["2021", "2022", "2023", "2024"], "valeurs": [1000, 1250, 1800, 1728],
                           "axe": {"min": 800, "max": 2000, "pas": 200}}, 4),
    "indices_base": ({"dates": ["2020", "2021", "2022"], "series": [{"nom": "a", "valeurs": [500, 550, 650]},
                                                                   {"nom": "b", "valeurs": [200, 210, 280]}],
                      "axe": {"min": 70, "max": 150, "pas": 10}, "nouvelle_base": 1}, 4),
    "panier_prix": ({"dates": ["2020", "2024"], "biens": [{"nom": "a", "p0": 500, "p1": 650, "q0": 10},
                                                         {"nom": "b", "p0": 200, "p1": 280, "q0": 40}]}, 3),
    "moyenne_mobile": ({"dates": list("abcdefg"), "valeurs": [12, 18, 15, 21, 24, 18, 27], "ordre": 3,
                        "axe": {"min": 6, "max": 36, "pas": 6}}, 4),
    "parametre_statistique": ({"nom": "x", "caractere": [0, 1] * 5, "echantillons": [[0, 1, 2], [3, 4, 5]]}, 3),
    "tous_les_echantillons": ({"valeurs": [2, 4, 6, 8]}, 4),
    "trois_distributions": ({"probas": [0.5, 0.3, 0.2], "effectifs": [5, 3, 2], "nom": "x"}, 4),
    "taille_echantillon": ({"probas": [0.5, 0.3, 0.2], "tailles": [1, 4, 25], "tolerance": 0.5, "nom": "x"}, 3),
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
    "quantiles_rangs": ({"valeurs": [9, 12, 6, 11, 14, 8, 10], "quantiles": [{"ordre": 0.25, "nom": "Q_1"},
                                                                          {"ordre": 0.75, "nom": "Q_3"}]}, 4),
    "quantile_cumule": ({"bornes": [0, 10, 20, 30], "effectifs": [4, 9, 5], "ordre": 0.25, "nom": "Q_1"}, 4),
    "dispersion": ({"valeurs": [6, 7, 8, 9, 10], "glisse": 20, "axe": {"min": 0, "max": 20, "pas": 5}}, 4),
    "boite_moustaches": ({"series": [{"nom": "A", "valeurs": [6, 7, 8, 9, 10]}], "axe": {"min": 0, "max": 20, "pas": 5}}, 4),
    "masquage": ({"valeurs": [6, 7, 8, 9, 10], "depart": 11, "arrivee": 40, "axe": {"min": 0, "max": 50, "pas": 10}}, 4),
    "correction_valeur": ({"valeurs": [6, 7, 8, 9], "fausse": 40, "juste": 8, "axe": {"min": 0, "max": 50, "pas": 10}}, 4),
    "boites_groupes": ({"series": [{"nom": "A", "valeurs": [6, 7, 8, 9, 18]}, {"nom": "B", "valeurs": [4, 7, 9, 12]}],
                        "moyennes": True, "axe": {"min": 0, "max": 20, "pas": 5}}, 4),
    "nuage_points": ({"points": [[2, 7], [4, 13], [6, 11], [8, 14], [10, 15]], "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 4, "max": 18, "pas": 2}, "nom_x": "x", "nom_y": "y", "moyen": True,
                      "sens": {"forme": "allonge", "texte": "croissant"}, "r": True}, 5),
    "erreur_standard_n": ({"mu": 20, "sigma": 12, "tailles": [36, 144, 576], "axe_x": {"min": 12, "max": 28, "pas": 2},
                           "axe_n": {"min": 0, "max": 600, "pas": 100}, "axe_es": {"min": 0, "max": 3, "pas": 0.5}}, 3),
    "sondages_repetes": ({"p": 0.5, "n": 400, "oui": [194, 188, 224, 205, 201], "axe": {"min": 38, "max": 62, "pas": 4}}, 4),
    "marge_sondage": ({"p": 0.54, "tailles": [400, 1600], "seuil": 50, "axe": {"min": 46, "max": 62, "pas": 2}}, 3),
    "variance_proportion": ({"lectures": [0.1, 0.3]}, 3),
    "covariance_rectangles": ({"points": [[2, 7], [4, 13], [6, 11], [8, 14], [10, 15]], "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 4, "max": 18, "pas": 2}, "nom_x": "x", "nom_y": "y"}, 4),
    "correlation_curseur": ({"valeurs": [1, 0, -0.9], "textes": ["a", "b", "c"]}, 3),
    "point_isole": ({"points": [[2, 7], [4, 13], [6, 11], [8, 14], [10, 15]], "vers": [12, 5], "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 4, "max": 18, "pas": 2}, "nom_x": "x", "nom_y": "y"}, 3),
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
    "charge_totale": ({"frequence": 50, "exponentielle": 2000, "seuil": 130000}, 4),
    "vraisemblance": ({"valeurs": [900, 1500, 2300, 700, 4800, 1100, 3200, 1900, 600, 2500], "comparer": 10}, 4),
    "ajustement_moments": ({"valeurs": [900, 1500, 2300, 700, 4800, 1100, 3200, 1900, 600, 2500], "classe": 1000}, 4),
    "khi2_effectifs": ({"classes": ["0", "1", "2+"], "observes": [109, 65, 26], "attendus": [108.67, 66.29, 25.04],
                        "ddl": 1, "seuil": 3.841}, 4),
    "ecart_ks": ({"valeurs": [900, 1500, 2300, 700, 4800, 1100, 3200, 1900, 600, 2500], "theta": 1950, "seuil": 0.409}, 4),
    "table_survie": ({"k": 1000450.59, "s": 0.999106875782, "g": 0.999549614043, "c": 1.103798111448, "omega": 116,
                      "age": 65, "duree": 10}, 4),
    "force_mortalite": ({"A": 0.000894, "B": 0.0000445, "c": 1.1038, "xmin": 20, "xmax": 90, "ages": [65, 75]}, 4),
    "esperance_aire": ({"l": [100, 90, 60, 20, 0]}, 4),
    "capital_differe": ({"assures": 1000, "survie": 0.62223, "taux": 2.5, "duree": 10, "age": 65}, 4),
    "flux_deces": ({"l": [100, 90, 60, 20, 0], "taux": 5, "duree": 2, "mixte": True}, 5),
    "rente_barres": ({"l": [100, 90, 60, 20, 0], "taux": 5, "differe": 2}, 5),
    "balance_duration": ({"flux": [[1, 80], [2, 80], [3, 1080]], "taux": 6, "choc": 1}, 4),
    "approx_convexite": ({"flux": [[1, 80], [2, 80], [3, 1080]], "taux": 6, "choc": 3}, 4),
    "surplus_redington": ({"actifs": [[5, 3917.63], [15, 6381.41]], "passifs": [[10, 10000]], "taux": 5, "ecart": 3}, 3),
    "swap_jambes": ({"spots": [3, 3.5, 4]}, 4),
    "composantes_taux": ({"titres": [{"nom": {"fr": "État", "en": "Government"}, "reel": 1.5, "inflation": 2.54},
                                     {"nom": "B", "reel": 1.5, "inflation": 2.54, "defaut": 0.52, "liquidite": 0.3}]}, 4),
    "sensibilite_taux": ({"k": 1000450.59, "s": 0.999106875782, "g": 0.999549614043, "c": 1.103798111448,
                          "omega": 116, "age": 65, "taux": [1, 2.5]}, 4),
    "qq_plot": ({"valeurs": [900, 1500, 2300, 700, 4800, 1100, 3200, 1900, 600, 2500], "theta": 1950}, 3),
    "franchise_plafond": ({"moyenne": 2500, "franchise": 250, "plafond": 10000, "frequence": 0.08}, 4),
    "densite_survie": ({"moyenne": 2000, "seuil": 5000, "xmax": 12000,
                        "pareto": {"theta": 4000, "alpha": 3}, "seuil_queue": 20000}, 4),
    "rectangles_integrale": ({"coefs": [0, 0, 1], "a": 0, "b": 1, "n": [4, 8, 16, 50], "tex": "f(x)=x^2", "nom": "x^2",
                              "x": {"min": 0, "max": 1, "pas": 0.25}, "y": {"min": 0, "max": 1, "pas": 0.25}}, 6),
    "aire_signee": ({"coefs": [4, -2], "a": 0, "b": 5, "zero": 2, "tex": "f(x)=4-2x", "x": {"min": 0, "max": 5, "pas": 1},
                     "y": {"min": -6, "max": 4, "pas": 2}}, 4),
    "famille_primitives": ({"coefs": [0, 1], "constantes": [0, 2, -2], "condition": 2, "x_tangente": 1, "tex": "f(x)=x",
                            "tex_primitives": "F(x)=x^2/2+C", "x": {"min": -3, "max": 3, "pas": 1},
                            "y": {"min": -3, "max": 6, "pas": 1}}, 4),
    "aire_accumulee": ({"coefs": [0, 4, -1], "a": 0, "b": 5, "zero": 4, "x_tangente": 2, "tex": "f(x)=4x-x^2",
                        "x": {"min": 0, "max": 5, "pas": 1}, "y": {"min": -6, "max": 4, "pas": 2},
                        "y_aire": {"min": 0, "max": 12, "pas": 4}}, 5),
    "valeur_moyenne": ({"coefs": [0, 0, 1], "a": 0, "b": 3, "tex": "f(x)=x^2", "x": {"min": 0, "max": 3, "pas": 1},
                        "y": {"min": 0, "max": 10, "pas": 2}}, 4),
    "schema_causal": ({"x": "jus", "y": "coupures", "z": "chaleur"}, 4),
    "facteur_confusion": ({"groupes": [{"nom": "A", "x": [2, 3, 4, 3], "y": [2, 3, 2, 1]}, {"nom": "B", "x": [6, 7, 8, 7], "y": [6, 7, 6, 5]}],
                           "axe_x": {"min": 0, "max": 10, "pas": 2}, "axe_y": {"min": 0, "max": 8, "pas": 2}}, 4),
    "moindres_carres": ({"x": [26, 28, 30, 32, 34], "y": [32, 36, 53, 58, 71], "essai": 2, "axe_pente": {"min": 1, "max": 9, "pas": 1},
                         "axe_x": {"min": 24, "max": 36, "pas": 2}, "axe_y": {"min": 20, "max": 80, "pas": 10}}, 5),
    "nettoyer_table": ({"colonnes": ["n", "x"], "lignes": [["1", "2"], ["2", "30"], ["3", "4"], ["1", "2"], ["4", "?"], ["5", "6"]],
                        "doublon": [0, 3], "corriger": {"ligne": 1, "colonne": 1, "valeur": "3"}, "manquante": 4}, 5),
    "taylor_approche": ({"fonction": "exp", "ordres": [1, 2, 3], "x": 1, "axe_x": {"min": -2, "max": 2, "pas": 1},
                         "axe_y": {"min": 0, "max": 6, "pas": 2}}, 5),
    "aire_rectangles": ({"b": 3, "n": [3, 6, 12]}, 5),
    "aire_substitution": ({"b": 2, "bandes": 8}, 4),
    "domaine_tranches": ({"c": 2}, 4),
    "loi_jointe": ({"densite": "6x", "support": "0 < x < y < 1", "points": [[0.25, 0.65], [0.7, 0.3]],
                    "evenement": "x + y < 1"}, 6),
    "jacobien_grille": ({"matrice": [[2, 1], [0, 1]], "axe_x": {"min": -1, "max": 4, "pas": 1}, "axe_y": {"min": -1, "max": 3, "pas": 1}}, 4),
    "cases_polaires": ({"rayon": 4}, 4),
    "cloche_aire": ({}, 4),
    "groupes_sur_droite": ({"groupes": [{"nom": "A", "x": [1, 3], "y": [15, 25]}, {"nom": "B", "x": [4, 8], "y": [30, 50]}],
                            "axe_x": {"min": 0, "max": 10, "pas": 2}, "axe_y": {"min": 0, "max": 60, "pas": 10}}, 4),
    "carres_normales": ({"valeurs": [1.2, -0.5, 2]}, 4),
    "simulation_loi": ({"loi": "khi2", "ddl": [3], "n": 2000, "graine": 34, "axe": {"min": 0, "max": 12, "pas": 2}}, 4),
    "famille_lois": ({"loi": "fisher", "ddl": [[2, 5], [5, 10], [10, 30]], "axe": {"min": 0, "max": 5, "pas": 1}, "ymax": 1}, 3),
    "lecture_quantile": ({"loi": "student", "ddl": [4], "ordre": 0.975, "lignes": [3, 4, 5], "colonnes": [0.95, 0.975],
                          "axe": {"min": -5, "max": 5, "pas": 1}, "bilateral": True, "observe": {"valeur": 1.633, "nom": "t"}}, 4),
    "degres_liberte": ({"ecarts": [0, -4, 3, -1, 2]}, 4),
    "arbre_lois": ({}, 5),
    "redressement": ({"groupes": [{"nom": "A", "contactes": 50, "repondants": 20, "oui": 16, "oui_absents": 24},
                                  {"nom": "B", "contactes": 50, "repondants": 40, "oui": 8, "oui_absents": 2}],
                      "personnes_par_point": 10, "legende_oui": "oui"}, 6),
    "calage": ({"table": [[25, 25], [50, 100]], "cibles_lignes": [80, 120], "cibles_colonnes": [110, 90],
                "noms_lignes": ["a", "b"], "noms_colonnes": ["c", "d"]}, 5),
    "taille_efficace": ({"n": 1000, "taille_grappe": 20, "rho": 0.05, "axe_m": {"max": 60, "pas": 10}}, 4),
    "jackknife": ({"valeurs": [41, 50, 56, 53], "noms": list("ABCD"), "axe": {"min": 0, "max": 60, "pas": 10}}, 4),
    "droite_prediction": ({"x": [2, 4, 6, 8, 10], "y": [15, 20, 30, 40, 45], "predire": 7,
                           "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 0, "max": 60, "pas": 10}}, 2),
    "carres_ecarts": ({"valeurs": [203, 199, 200, 197, 201], "unite": "g"}, 5),
    "bandes_ecart_type": ({"series": [{"nom": "A", "valeurs": [3, 5, 6, 7, 9]}, {"nom": "B", "valeurs": [1, 6, 11]}],
                           "axe": {"min": 0, "max": 20, "pas": 5}}, 3),
    "changement_unite": ({"valeurs": [3, 5, 6, 7, 9], "plus": 4, "fois": 2, "axe": {"min": 0, "max": 20, "pas": 5}}, 3),
    "echantillons_n1": ({"population": [3, 6, 9]}, 4),
    "score_z": ({"series": [{"nom": "Saut", "moyenne": 380, "ecart": 25, "valeur": 420, "etiquette": "420 cm"}]}, 2),
    "droite_repere": ({"points": [[2, 500], [6, 1100]], "x": {"min": 0, "max": 10, "pas": 2},
                       "y": {"min": 0, "max": 1800, "pas": 300}}, 4),
    "droites_pentes": ({"b": 1, "pentes": [2, 0, -1], "x": {"min": -3, "max": 3, "pas": 1}, "y": {"min": -3, "max": 5, "pas": 1}}, 3),
    "croissances_comparees": ({"lineaire": {"u0": 10, "r": 10, "nom": "a"}, "geometrique": {"u0": 2, "q": 2, "nom": "b"}, "n": 6,
                    "y": {"min": 0, "max": 140, "pas": 20}}, 3),
    "somme_geometrique": ({"q": 3, "n": 4}, 4),
    "factorielle": ({"objets": ["A", "B", "C"]}, 4),
    "nombre_e": ({"parts": [1, 2, 4, 12, 365]}, 4),
    "exp_ln": ({}, 4),
    "echelle_log": ({"u0": 5, "q": 3, "n": 6, "y": {"min": 0, "max": 4000, "pas": 1000}, "decades": 4}, 4),
    "carre_complete": ({"p": 6, "k": 16}, 4),
    "paraboles_discriminant": ({"a": 1, "b": -4, "c": [3, 4, 5], "x": {"min": -1, "max": 5, "pas": 1},
                                "y": {"min": -2, "max": 6, "pas": 2}}, 3),
    "parabole_signe": ({"a": 1, "b": -3, "c": -10, "sens": "<=", "x": {"min": -4, "max": 7, "pas": 1},
                        "y": {"min": -15, "max": 15, "pas": 5}}, 4),
    "plans_tirage": ({"zones": [{"nom": "A", "blocs": 6}, {"nom": "B", "blocs": 3}, {"nom": "C", "blocs": 1}], "par_bloc": 10,
                      "n": 20}, 4),
    "variance_strates": ({"strates": [{"poids": 0.6, "moyenne": 20, "ecart": 5}, {"poids": 0.3, "moyenne": 30, "ecart": 10},
                                      {"poids": 0.1, "moyenne": 50, "ecart": 20}], "n": 200}, 4),
    "effet_grappe": ({"m": 10, "b": 20, "rhos": [0, 1, 0.05]}, 4),
    "poids_echantillon": ({"strates": [{"nom": "A", "N": 6000, "n": 75, "moyenne": 20}, {"nom": "B", "N": 3000, "n": 75, "moyenne": 30}],
                           "axe": {"min": 0, "max": 60, "pas": 10}}, 4),
}
BAOBAB = {"nom": "Baobab", "effectifs": [80, 20], "favorables": [40, 18]}
SOLEIL = {"nom": "Soleil", "effectifs": [20, 80], "favorables": [8, 64]}
EXEMPLES["mosaique"] = ({"groupes": ["a", "b"], "panneaux": [BAOBAB, SOLEIL]}, 3)
EXEMPLES["simpson_droites"] = ({"groupes": ["a", "b"], "series": [BAOBAB, SOLEIL], "part_commune": 0.5,
                                "axe": {"min": 30, "max": 100, "pas": 10}}, 3)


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
    ("deux_des", {"condition": {"somme": 7, "double": True}}),
    ("frequence", {"p": 1.2, "n": 1000}),
    ("chaine_evolutions", {"dates": ["a", "b", "c"], "valeurs": [10, 0, 12], "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("indices_base", {"dates": ["a", "b", "c"], "series": [{"nom": "x", "valeurs": [1, 2, 3]}, {"nom": "y", "valeurs": [1, 1, 1]}],
                      "axe": {"min": 70, "max": 150, "pas": 10}, "nouvelle_base": 1}),
    ("panier_prix", {"dates": ["a", "b"], "biens": [{"nom": "x", "p0": 1, "p1": 2, "q0": 3, "q1": 4}, {"nom": "y", "p0": 1, "p1": 2, "q0": 3}]}),
    ("moyenne_mobile", {"dates": list("abcde"), "valeurs": [1, 2, 3, 4, 5], "ordre": 4, "axe": {"min": 0, "max": 10, "pas": 2}}),
    ("quantiles_rangs", {"valeurs": [1, 2, 3, 4], "quantiles": [{"ordre": 1.2, "nom": "q"}]}),
    ("quantile_cumule", {"bornes": [0, 10, 20], "effectifs": [4, 0], "ordre": 0.5, "nom": "Me"}),
    ("dispersion", {"valeurs": [6, 7, 8, 9], "glisse": 8, "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("boite_moustaches", {"series": [{"nom": "A", "valeurs": [6, 7, 8, 30]}], "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("secante_tangente", {"coefs": [0, 0, 1], "a": 3, "pas": [1, 2], "x": {"min": 0, "max": 6, "pas": 1},
                          "y": {"min": 0, "max": 30, "pas": 5}}),
    ("pente_courbe", {"coefs": [0, 0, 1], "arrets": [-2, 0, 5], "derivee": "", "x": {"min": -3, "max": 3, "pas": 1},
                      "y": {"min": -1, "max": 7, "pas": 1}, "y_pente": {"min": -6, "max": 6, "pas": 2}}),
    ("chaine_facteurs", {"etiquettes": ["x", "u", "y"], "pas": 0.01, "facteurs": [5, 4], "noms": ["a", "b"]}),
    ("plans_tirage", {**EXEMPLES["plans_tirage"][0], "n": 15}),
    ("plans_tirage", {**EXEMPLES["plans_tirage"][0], "n": 10, "zones": [{"nom": "A", "blocs": 5}, {"nom": "B", "blocs": 4}]}),
    ("variance_strates", {"strates": [{"poids": 0.6, "moyenne": 20, "ecart": 5}, {"poids": 0.3, "moyenne": 30, "ecart": 10}], "n": 200}),
    ("effet_grappe", {"m": 10, "b": 20, "rhos": [1.2]}),
    ("poids_echantillon", {**EXEMPLES["poids_echantillon"][0], "strates": [{"nom": "A", "N": 100, "n": 30, "moyenne": 20}] * 2}),
    ("masquage", {"valeurs": [6, 7, 8, 9, 10], "depart": 8, "arrivee": 40, "axe": {"min": 0, "max": 50, "pas": 10}}),
    ("masquage", {"valeurs": [6, 7, 8], "depart": 9, "arrivee": 40, "axe": {"min": 0, "max": 50, "pas": 10}}),
    ("correction_valeur", {"valeurs": [6, 7, 8, 9], "fausse": 40, "juste": 8, "axe": {"min": 5, "max": 45, "pas": 10}}),
    ("boites_groupes", {"series": [{"nom": "A", "valeurs": [6, 7, 8, 9]}], "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("nuage_points", {"points": [[2, 7], [4, 13], [6, 11], [8, 30]], "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 4, "max": 18, "pas": 2}, "nom_x": "x", "nom_y": "y"}),
    ("nuage_points", {"points": [[2, 7], [4, 7], [6, 7], [8, 7]], "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 4, "max": 18, "pas": 2}, "nom_x": "x", "nom_y": "y", "r": True}),
    ("covariance_rectangles", {"points": [[2, 7], [4, 13]], "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 4, "max": 18, "pas": 2}, "nom_x": "x", "nom_y": "y"}),
    ("correlation_curseur", {"valeurs": [0, 1.2], "textes": ["a", "b"]}),
    ("point_isole", {"points": [[2, 7], [4, 13], [6, 11], [8, 14], [10, 15]], "vers": [40, 5], "axe_x": {"min": 0, "max": 12, "pas": 2}, "axe_y": {"min": 4, "max": 18, "pas": 2}, "nom_x": "x", "nom_y": "y"}),
    ("carre_complete", {"p": 5, "k": 6}),
    ("carre_complete", {"p": 6, "k": 10}),
    ("paraboles_discriminant", {"a": 1, "b": -4, "c": [5, 4, 3], "x": {"min": -1, "max": 5, "pas": 1},
                                "y": {"min": -2, "max": 6, "pas": 2}}),
    ("parabole_signe", {"a": 1, "b": 0, "c": 4, "sens": ">=", "x": {"min": -3, "max": 3, "pas": 1},
                        "y": {"min": 0, "max": 10, "pas": 2}}),
    ("arbre_bayes", {"classes": [{"nom": "J", "court": "J", "poids": 20, "taux": 15},
                                 {"nom": "A", "court": "A", "poids": 70, "taux": 5}], "evenement": "s"}),
    ("arbre_bayes", {"classes": [{"nom": "J", "court": "J", "poids": 100, "taux": 15}], "evenement": "s"}),
    ("binomiale_poisson", {"n": 20, "p": 0}),
    ("binomiale_poisson", {"n": 3, "p": 5, "kmax": 5}),
    ("mediane_moyenne", {"valeurs": [8, 12, 15], "aberrante": 10}),
    ("mediane_moyenne", {"valeurs": [1, 2, 2]}),
    ("densite_survie", {"moyenne": 2000, "seuil": 9000, "xmax": 8000}),
    ("grands_nombres", {"probabilite": 1, "cout": 10000, "n": 5000}),
    ("charge_totale", {"frequence": 50, "valeurs": [1, 2], "probabilites": [0.5, 0.4], "seuil": 20}),
    ("vraisemblance", {"valeurs": [100, 200]}),
    ("vraisemblance", {"valeurs": [100, 200, 300], "theta_min": 250}),
    ("vraisemblance", {"valeurs": [100, 200, 300], "comparer": 1}),
    ("ajustement_moments", {"valeurs": [100, 200, 300]}),
    ("khi2_effectifs", {"classes": ["0", "1", "2", "3+"], "observes": [109, 65, 22, 4], "attendus": [108.67, 66.29, 20.22, 4.82],
                        "ddl": 2, "seuil": 5.991}),
    ("khi2_effectifs", {"classes": ["0", "1"], "observes": [109, 91], "attendus": [100, 50], "ddl": 1, "seuil": 3.841}),
    ("ecart_ks", {"valeurs": [900, 1500, 2300], "theta": 1950, "seuil": 1.36}),
    ("table_survie", {"k": 1e6, "s": 0.999, "g": 0.9995, "c": 1.1, "omega": 116, "age": 110, "duree": 10}),
    ("force_mortalite", {"A": 0.0009, "B": 0.00004, "c": 1.1, "xmax": 40, "ages": [30]}),
    ("esperance_aire", {"l": [100, 90, 95, 0]}),
    ("capital_differe", {"assures": 1050, "survie": 0.6, "taux": 2.5, "duree": 10, "age": 65}),
    ("capital_differe", {"assures": 1000, "survie": 1.2, "taux": 2.5, "duree": 10, "age": 65}),
    ("flux_deces", {"l": [100, 90, 60, 20, 0], "taux": 5, "duree": 5}),
    ("flux_deces", {"l": [100, 110, 60], "taux": 5}),
    ("rente_barres", {"l": [100, 90, 60, 20, 0], "taux": 5, "differe": 4}),
    ("balance_duration", {"flux": [[2, 80], [1, 80]], "taux": 6}),
    ("balance_duration", {"flux": [[1, 80]], "taux": 6, "choc": 8}),
    ("approx_convexite", {"flux": [[1, 80]], "taux": 2, "choc": 3}),
    ("surplus_redington", {"actifs": [[5, 100]], "passifs": [[10, 100]], "taux": 3, "ecart": 4}),
    ("swap_jambes", {"spots": [3]}),
    ("composantes_taux", {"titres": [{"nom": "A", "reel": 2}]}),
    ("composantes_taux", {"titres": [{"nom": "A", "reel": 2, "inflation": -1}]}),
    ("rente_barres", {"l": [100, 0, 0], "taux": 5}),
    ("sensibilite_taux", {"k": 1e6, "s": 0.999, "g": 0.9995, "c": 1.1, "omega": 116, "age": 65, "taux": [8]}),
    ("qq_plot", {"valeurs": [900, -1500, 2300], "theta": 1950}),
    ("ajustement_moments", {"valeurs": [5, 5, 5, 5, 5]}),
    ("ajustement_moments", {"valeurs": [1, 2, 3, 4, 5], "xmax": 4}),
    ("franchise_plafond", {"moyenne": 2500, "franchise": 250, "plafond": 200}),
    ("franchise_plafond", {"moyenne": -1, "franchise": 250}),
    ("densite_survie", {"moyenne": 2000, "seuil": 5000, "pareto": {"theta": 4000, "alpha": 1}}),
    # intégrales : fonction non monotone, « zero » qui n'est pas une racine, condition absente, aire hors du repère, f négative
    ("rectangles_integrale", {"coefs": [0, 4, -1], "a": 0, "b": 4, "n": [4], "tex": "f", "nom": "f", "x": {"min": 0, "max": 5, "pas": 1}, "y": {"min": -6, "max": 4, "pas": 2}}),
    ("aire_signee", {"coefs": [4, -2], "a": 0, "b": 5, "zero": 3, "tex": "f", "x": {"min": 0, "max": 5, "pas": 1}, "y": {"min": -6, "max": 4, "pas": 2}}),
    ("famille_primitives", {"coefs": [0, 1], "constantes": [0, 2], "condition": 1, "x_tangente": 1, "tex": "f",
                            "tex_primitives": "F", "x": {"min": 0, "max": 5, "pas": 1}, "y": {"min": -6, "max": 4, "pas": 2}}),
    ("aire_accumulee", {"coefs": [0, 4, -1], "a": 0, "b": 5, "zero": 4, "x_tangente": 2, "tex": "f", "x": {"min": 0, "max": 5, "pas": 1}, "y": {"min": -6, "max": 4, "pas": 2},
                        "y_aire": {"min": 0, "max": 10, "pas": 2}}),
    ("valeur_moyenne", {"coefs": [4, -2], "a": 0, "b": 5, "tex": "f", "x": {"min": 0, "max": 5, "pas": 1}, "y": {"min": -6, "max": 4, "pas": 2}}),
    ("schema_causal", {"x": "jus", "y": "coupures"}),
    ("moindres_carres", {**EXEMPLES["moindres_carres"][0], "essai": 5}),
    ("moindres_carres", {**EXEMPLES["moindres_carres"][0], "x": [30, 30, 30, 30, 30]}),
    ("nettoyer_table", {**EXEMPLES["nettoyer_table"][0], "doublon": [0, 2]}),
    ("nettoyer_table", {**EXEMPLES["nettoyer_table"][0], "manquante": 5}),
    ("nettoyer_table", {**EXEMPLES["nettoyer_table"][0], "corriger": {"ligne": 0, "colonne": 1, "valeur": "3"}}),
    ("erreur_standard_n", {**EXEMPLES["erreur_standard_n"][0], "tailles": [144, 36]}),
    ("sondages_repetes", {**EXEMPLES["sondages_repetes"][0], "oui": [0, 188, 224, 205, 201]}),
    ("sondages_repetes", {**EXEMPLES["sondages_repetes"][0], "unite": ""}),
    ("marge_sondage", {**EXEMPLES["marge_sondage"][0], "seuil": 70}),
    ("variance_proportion", {"lectures": [0.5]}),
    ("groupes_sur_droite", {**EXEMPLES["groupes_sur_droite"][0], "groupes": EXEMPLES["groupes_sur_droite"][0]["groupes"][::-1]}),
    ("groupes_sur_droite", {**EXEMPLES["groupes_sur_droite"][0], "groupes": EXEMPLES["groupes_sur_droite"][0]["groupes"][:1]}),
    ("carres_normales", {"valeurs": [1.2, 3]}),
    ("simulation_loi", {**EXEMPLES["simulation_loi"][0], "ddl": [3, 4]}),
    ("simulation_loi", {**EXEMPLES["simulation_loi"][0], "loi": "gamma"}),
    ("famille_lois", {**EXEMPLES["famille_lois"][0], "montrer": 2}),
    ("lecture_quantile", {**EXEMPLES["lecture_quantile"][0], "ddl": [9]}),
    ("lecture_quantile", {**EXEMPLES["lecture_quantile"][0], "observe": {"valeur": 12, "nom": "t"}}),
    ("degres_liberte", {"ecarts": [1, 2, 3]}),
    ("redressement", {**EXEMPLES["redressement"][0], "groupes": [{"nom": "A", "contactes": 50, "repondants": 20, "oui": 21, "oui_absents": 0}] * 2}),
    ("calage", {**EXEMPLES["calage"][0], "cibles_lignes": [80, 100]}),
    ("calage", {**EXEMPLES["calage"][0], "table": [[0, 50], [50, 100]]}),
    ("taille_efficace", {**EXEMPLES["taille_efficace"][0], "rho": 0}),
    ("jackknife", {**EXEMPLES["jackknife"][0], "noms": ["A", "B"]}),
    ("droite_prediction", {**EXEMPLES["droite_prediction"][0], "predire": 11}),
    ("taylor_approche", {**EXEMPLES["taylor_approche"][0], "ordres": [2, 1]}),
    ("taylor_approche", {**EXEMPLES["taylor_approche"][0], "x": 5}),
    ("aire_rectangles", {"b": 3, "n": [6]}),
    ("jacobien_grille", {**EXEMPLES["jacobien_grille"][0], "matrice": [[2, 1], [4, 2]]}),
    ("jacobien_grille", {**EXEMPLES["jacobien_grille"][0], "matrice": [[9, 1], [0, 1]]}),
    ("droite_prediction", {**EXEMPLES["droite_prediction"][0], "extrapoler": 5}),
    ("carres_ecarts", {"valeurs": [5, 5, 5]}),
    ("bandes_ecart_type", {"series": [{"nom": "A", "valeurs": [6, 7, 30]}], "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("changement_unite", {"valeurs": [3, 12], "plus": 4, "fois": 2, "axe": {"min": 0, "max": 20, "pas": 5}}),
    ("echantillons_n1", {"population": [3, 3, 9]}),
    ("score_z", {"series": [{"nom": "A", "moyenne": 10, "ecart": 0, "valeur": 9, "etiquette": "9"}]}),
    ("mosaique", {"groupes": ["a", "b"], "panneaux": [{"nom": "x", "effectifs": [10, 20], "favorables": [11, 3]}]}),
    ("simpson_droites", {"groupes": ["a", "b"], "series": [BAOBAB, SOLEIL], "part_commune": 1,
                         "axe": {"min": 30, "max": 100, "pas": 10}}),
    ("droite_repere", {"points": [[6, 500], [2, 1100]], "x": {"min": 0, "max": 10, "pas": 2}, "y": {"min": 0, "max": 1800, "pas": 300}}),
    ("croissances_comparees", {"lineaire": {"u0": 10, "r": 10, "nom": "a"}, "geometrique": {"u0": 2, "q": 2, "nom": "b"}, "n": 3,
                    "y": {"min": 0, "max": 140, "pas": 20}}),
    ("somme_geometrique", {"q": 1, "n": 4}),
    ("factorielle", {"objets": ["A", "A", "B"]}),
    ("nombre_e", {"parts": [1, 3, 4]}),
    ("echelle_log", {"u0": 5, "q": 3, "n": 6, "y": {"min": 0, "max": 4000, "pas": 1000}, "decades": 3}),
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


def test_moyenne_mobile_centree_efface_un_cycle_et_garde_la_droite():
    from lmec.manga.vectoriel.catalogue_temps import moyennes_mobiles, poids_mobile
    assert poids_mobile(3) == [1, 1, 1] and poids_mobile(4) == [0.5, 1, 1, 1, 0.5]
    saison = [6, -2, -8, 4]
    tendance = [20 + 2 * t for t in range(1, 13)]
    serie = [t + saison[i % 4] for i, t in enumerate(tendance)]
    assert moyennes_mobiles(serie, 4) == tendance[2:-2]
    assert moyennes_mobiles([12, 18, 15, 21, 24, 18, 27, 30, 24], 3) == [15, 18, 20, 21, 23, 25, 27]


def test_lois_d_echantillonnage_exactes():
    from lmec.manga.vectoriel.catalogue_echantillonnage import echantillons, loi_moyenne
    v = [2, 4, 6, 8]
    assert len(echantillons(v, 2, False)) == 6 and len(echantillons(v, 2, True)) == 16
    for remise in (False, True):
        e = echantillons(v, 2, remise)
        assert sum(sum(x) / 2 for x in e) / len(e) == 5
    p = [0.20, 0.26, 0.20, 0.15, 0.10, 0.05, 0.04]          # vidéo 32 : chances annoncées par la voix
    for n, attendu in ((1, 20), (4, 54), (25, 87), (100, 99.8)):
        loi = loi_moyenne(p, n)
        assert abs(sum(loi) - 1) < 1e-9 and abs(sum(s * q for s, q in enumerate(loi)) / n - 2) < 1e-9
        pr = 100 * sum(q for s, q in enumerate(loi) if abs(s / n - 2) <= 0.5 + 1e-9)
        assert round(pr, 1 if n == 100 else 0) == attendu


@pytest.mark.parametrize("nom,donnees", [
    ("parametre_statistique", {"nom": "x", "caractere": [0, 1] * 5, "echantillons": [[0, 0, 2], [3, 4, 5]]}),
    ("tous_les_echantillons", {"valeurs": [2, 2, 6]}),
    ("tous_les_echantillons", {"valeurs": [1, 2, 3, 4, 5], "remise": True}),
    ("trois_distributions", {"probas": [0.5, 0.3, 0.1], "effectifs": [5, 3, 2], "nom": "x"}),
    ("taille_echantillon", {"probas": [0.5, 0.3, 0.2], "tailles": [4, 1], "tolerance": 0.5, "nom": "x"}),
])
def test_echantillonnage_donnees_refusees(nom, donnees):
    with pytest.raises(PageInvalide):
        pages.construire(page(nom, donnees), "fr")


def test_plafond_du_score_z():
    """Vidéo 10 : |z| ≤ racine de n − 1 (division par n), atteint quand toutes les autres valeurs sont égales."""
    from math import sqrt
    from statistics import fmean, pstdev
    z = lambda v: max(abs(x - fmean(v)) for x in v) / pstdev(v)            # noqa: E731
    mangues = [310, 320, 330, 340, 350, 350, 360, 370, 380]
    assert all(z(mangues + [x]) < 3 for x in (500, 3500, 10 ** 6))
    assert z([5] * 10 + [9]) == pytest.approx(sqrt(10)) and sqrt(10) > 3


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


def test_correlation_valeurs_du_cours():
    """Vidéo 13 : coefficients annoncés dans la fiche, et r insensible aux unités."""
    from lmec.manga.vectoriel.catalogue import correlation
    eleves = [[2, 7], [4, 13], [6, 11], [8, 14], [10, 15]]
    assert correlation(eleves) == pytest.approx(0.85)
    assert correlation([[60 * x, 1.1 * y + 5] for x, y in eleves]) == pytest.approx(0.85)
    assert correlation([[1, 9], [2, 11], [3, 5], [4, 7], [5, 3]]) == pytest.approx(-0.8)
    assert correlation([[5, 40], [10, 70], [15, 50], [20, 60], [25, 80]]) == pytest.approx(0.7)
    assert correlation([[1, 2], [2, 8], [3, 10], [4, 8], [5, 2]]) == pytest.approx(0)
    musique = [[2, 9], [2, 13], [4, 9], [4, 13], [3, 11]]
    assert correlation(musique + [[3, 12]]) == pytest.approx(0)
    assert correlation(musique + [[14, 19]]) == pytest.approx(0.86, abs=0.005)
    with pytest.raises(PageInvalide):
        correlation([[1, 5], [2, 5], [3, 5]])


def test_correlation_curseur_a_exactement_le_r_annonce():
    """Les deux séries de base sont centrées, réduites et non corrélées (animations.py se lit sans Manim)."""
    import importlib, sys, types
    from pathlib import Path
    dossier = Path(__file__).resolve().parents[1] / "lmec" / "manga" / "vectoriel"
    faux = types.ModuleType("rendu_manim")
    for c in ("ALERTE", "BLANC", "BLEU", "CASE", "ENCRE", "GRIS", "OR"):
        setattr(faux, c, "#" + c)
    noms = ("rendu_manim", "animations", "liaisons", "exploration", "sondages", "lois_echantillon", "densites", "sondage", "analyse", "non_reponse", "lois_jointes", "jointes_calcul")      # animations.py charge les autres modules
    avant = {n: sys.modules.pop(n, None) for n in noms}
    sys.modules["rendu_manim"] = faux
    sys.path.insert(0, str(dossier))
    try:
        module = importlib.import_module("animations")
    finally:
        sys.path.remove(str(dossier))
        for n in noms:
            sys.modules.pop(n, None)
            if avant[n] is not None:
                sys.modules[n] = avant[n]
    x, e = module._paire_orthogonale()
    for r in (1, 0.85, 0.4, 0, -0.9):
        pts = [[a, r * a + (1 - r * r) ** 0.5 * b] for a, b in zip(x, e)]
        assert module.correlation(pts) == pytest.approx(r, abs=1e-9)


def test_lois_khi2_student_fisher_valeurs_des_tables():
    """Vidéo 34 : quantiles des tables usuelles, queues annoncées par la voix, et liens entre les trois lois."""
    from math import exp, log
    from lmec.manga.vectoriel.densites import densite, moments, quantile_loi as q, repartition as r
    tables = [("khi2", [1], 0.95, 3.841), ("khi2", [3], 0.95, 7.815), ("khi2", [5], 0.95, 11.070), ("khi2", [10], 0.95, 18.307),
              ("khi2", [15], 0.95, 24.996), ("student", [1], 0.975, 12.706), ("student", [4], 0.975, 2.776), ("student", [4], 0.95, 2.132),
              ("student", [8], 0.975, 2.306), ("student", [9], 0.975, 2.262), ("student", [10], 0.975, 2.228), ("student", [15], 0.975, 2.131),
              ("student", [30], 0.975, 2.042), ("normale", [], 0.975, 1.960), ("fisher", [5, 10], 0.95, 3.326), ("fisher", [10, 5], 0.95, 4.735),
              ("fisher", [1, 10], 0.95, 4.965), ("fisher", [15, 9], 0.95, 3.006), ("fisher", [10, 5], 0.05, 0.3007)]
    for loi, ddl, p, attendu in tables:
        assert q(loi, ddl, p) == pytest.approx(attendu, abs=0.0006), (loi, ddl, p)
    assert q("student", [10], 0.975) ** 2 == pytest.approx(q("fisher", [1, 10], 0.95))
    assert q("fisher", [10, 5], 0.05) == pytest.approx(1 / q("fisher", [5, 10], 0.95))
    assert q("khi2", [2], 0.95) == pytest.approx(-2 * log(0.05)) and 1 - r("khi2", [2], 4) == pytest.approx(exp(-2))
    assert 2 * (1 - r("student", [4], 1.96)) == pytest.approx(0.1216, abs=0.0001)
    for loi, ddl, haut in (("khi2", [5], 120), ("fisher", [5, 12], 400)):                  # aire et espérance par trapèzes
        pas = haut / 80000
        xs = [pas * i for i in range(80001)]
        ys = [densite(loi, ddl, x) for x in xs]
        assert sum(ys) * pas == pytest.approx(1, abs=2e-3)
        assert sum(x * y for x, y in zip(xs, ys)) * pas == pytest.approx(moments(loi, ddl)[0], abs=5e-3)


def test_marge_d_erreur_valeurs_du_cours():
    """Vidéo 33 : marges annoncées dans la fiche, jamais au-dessus de 1/racine de n."""
    from lmec.manga.vectoriel.catalogue_sondages import marge
    assert 100 * marge(0.54, 400) == pytest.approx(4.9, abs=0.05)
    assert 100 * marge(0.54, 1600) == pytest.approx(2.4, abs=0.05)
    assert 100 * marge(0.2, 400) == pytest.approx(3.92)
    assert 100 * marge(0.64, 1000) == pytest.approx(3.0, abs=0.05)
    assert all(marge(k / 20, n) <= n ** -0.5 for k in range(21) for n in (100, 400, 1000))


def test_variance_ecart_type_et_division_par_n_moins_1():
    """Convention de la vidéo 9 : σ² divisée par n ; sur tous les échantillons de taille 2, n − 1 redonne σ²."""
    from lmec.manga.vectoriel.catalogue import moyenne_ecart
    assert moyenne_ecart([203, 199, 200, 197, 201]) == (200, 2)
    assert moyenne_ecart([191, 203, 200, 197, 209]) == (200, 6)
    assert moyenne_ecart([40, 70, 50, 100, 40, 70, 40, 70]) == (60, 20)
    pop = [3, 6, 9]
    carres = [(a - (a + b) / 2) ** 2 + (b - (a + b) / 2) ** 2 for a in pop for b in pop]
    sigma2 = moyenne_ecart(pop)[1] ** 2
    assert abs(sum(carres) / 9 - sigma2) < 1e-9                            # division par n − 1 = 1
    assert abs(sum(c / 2 for c in carres) / 9 - sigma2 / 2) < 1e-9         # division par n = 2 : trop petit


def test_loi_jointe_calculs_exacts():
    """Loi jointe f = 6x sur 0 < x < y < 1 (Parcours probabilités 16, DEC-133) : marginale, P(X + Y < 1) = 1/4 dans
    les deux ordres, coupure en y = 1/2 ; deuxième exemple f = 24xy sur le triangle x + y < 1."""
    from fractions import Fraction as F
    from lmec.manga.vectoriel import jointes_calcul as J
    p, S = J.polynome("6x"), J.inegalites("0 < x < y < 1")
    pts = J.polygone(S)
    assert J.aire_polygone(pts) == F(1, 2) and J.masse(p, S, pts, "x") == J.masse(p, S, pts, "y") == 1
    (u, v, lo, hi), = J.morceaux(S, pts, "x")
    assert J.integrer_tranche(p, lo, hi, "x") == {1: 6, 2: -6}
    E = S + J.inegalites("x + y < 1")
    pe = J.polygone(E)
    assert J.masse(p, E, pe, "x") == J.masse(p, E, pe, "y") == F(1, 4)
    assert [m[0] for m in J.morceaux(E, pe, "y")] == [0, F(1, 2)]
    q, T = J.polynome("24xy"), J.inegalites("x >= 0, y >= 0, x + y <= 1")
    assert J.masse(q, T, J.polygone(T)) == 1
    assert J.poly2_tex(q) == r"24x\cdot y" and J.droite_tex((1, -1), "x") == "1-x"


@pytest.mark.parametrize("donnees", [
    {"densite": "2x", "support": "0 < x < y < 1"},                       # masse 1/3
    {"densite": "6x", "support": "0 < x < 1"},                           # support non borné
    {"densite": "6x-4", "support": "0 < x < y < 1"},                     # densité négative
    {"densite": "6x", "support": "0 < x < y < 1", "evenement": "x > 2"}, # événement hors du support
    {"densite": "6x", "support": "0 < x < y < 1", "points": [[1, 2], [0, 0], [1, 1], [2, 2]]},
])
def test_loi_jointe_donnees_refusees(donnees):
    with pytest.raises(PageInvalide):
        pages.construire(page("loi_jointe", donnees), "fr")
