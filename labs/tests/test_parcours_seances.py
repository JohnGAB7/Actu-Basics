"""Séances des parcours statistique, probabilités, mathématiques et Excel (JG, 23/12/2026).

Structure, traduction anglaise, chiffres recalculés indépendamment et exercices de code vérifiés contre un corrigé.
"""
import importlib
import re
from contextlib import contextmanager
from fractions import Fraction
from math import comb, isclose

import pytest
from itertools import combinations

from tools import construire as c
from tools import validation_contenus as v

LABS = ["statistique", "probabilites", "mathematiques", "excel"]


@contextmanager
def lab(nom):
    c.choisir_lab(nom)
    v.choisir_lab(nom)
    try:
        yield
    finally:
        c.choisir_lab("actuariat")
        v.choisir_lab("actuariat")


def _seances():
    out = []
    for nom in LABS:
        with lab(nom):
            out += [(nom, sid) for _, _, sid in c.seances(c.charger_parcours())]
    return out


SEANCES = _seances()


def _etape(nom, sid, type_):
    # The placement test, when there is one, is not the session's own quiz.
    with lab(nom):
        return next(e for e in c.charger_seance(sid)["etapes"]
                    if e["type"] == type_ and not e["titre"].startswith("Test de positionnement"))


def _nombre(texte):
    return float(texte.replace(" ", "").replace(",", ".").replace("%", "")) / (100 if "%" in texte else 1)


def test_chaque_parcours_de_base_a_des_seances():
    assert {nom for nom, _ in SEANCES} == set(LABS)


@pytest.mark.parametrize("nom,sid", SEANCES, ids=[s for _, s in SEANCES])
def test_structure_et_traduction(nom, sid):
    with lab(nom):
        s = c.charger_seance(sid)
        assert c.verifier_seance(s) == [], sid
        assert c.verifier_traduction(sid) == [], sid
        assert c.charger_seance(sid, "en")["titre"] != s["titre"]




def _codes():
    out = []
    for nom, sid in SEANCES:
        with lab(nom):
            for e in c.charger_seance(sid)["etapes"]:
                if e["type"] == "code":
                    for t in e["tests"]:
                        out.append((e["fichier"], t))
    return out


CODES = _codes()


@pytest.mark.parametrize("fichier,t", CODES, ids=[t["nom"] for _, t in CODES])
def test_corrige_passe_les_tests(fichier, t):
    """Garde-fou : le corrigé indépendant passe chaque test, sinon c'est le test qui est faux."""
    dossier = fichier.split("/")[1]
    ref = importlib.import_module(f"tests.{dossier}.reference")
    assert eval(t["expr"], vars(ref).copy())


@pytest.mark.parametrize("fichier,t", CODES, ids=[t["nom"] for _, t in CODES])
def test_ton_code(fichier, t):
    module = importlib.import_module(fichier.removesuffix(".py").replace("/", "."))
    try:
        resultat = eval(t["expr"], vars(module).copy())
    except NotImplementedError:
        pytest.skip("Fonction pas encore écrite : à toi de jouer.")
    assert resultat, t["nom"]


@pytest.mark.parametrize("fichier", sorted({f for f, _ in CODES}))
def test_depart_identique_au_fichier(fichier):
    """Le code de départ affiché dans la séance est celui du fichier d'exercice (squelettes seulement)."""
    from pathlib import Path
    texte = (Path(c.RACINE) / fichier).read_text(encoding="utf-8")
    assert "raise NotImplementedError" in texte
    for nom, sid in SEANCES:
        with lab(nom):
            for e in c.charger_seance(sid)["etapes"]:
                if e["type"] == "code" and e["fichier"] == fichier:
                    for ligne in e["depart"].splitlines():
                        if ligne.startswith("def "):
                            assert ligne in texte


def _guides():
    out = []
    for nom, sid in SEANCES:
        for langue in ("fr", "en"):
            with lab(nom):
                for e in c.charger_seance(sid, langue)["etapes"]:
                    if e["type"] == "code" and ("solution" in e or "exemple" in e):
                        out.append((f"{sid}-{langue}", e))
    return out


GUIDES = _guides()


@pytest.mark.parametrize("sid,e", GUIDES, ids=[s for s, _ in GUIDES])
def test_solution_expliquee_passe_les_tests(sid, e):
    """La solution montrée dans la séance passe tous les tests ; l'exemple résolu s'exécute sans erreur."""
    import contextlib, io
    if "solution" in e:
        espace = {}
        exec(e["solution"]["python"], espace)
        for t in e["tests"]:
            assert eval(t["expr"], dict(espace)), t["nom"]
    if "exemple" in e:
        with contextlib.redirect_stdout(io.StringIO()) as sortie:
            exec(e["exemple"]["python"], {})
        # The worked example teaches other functions than the ones to write.
        noms = {l.split("(")[0][4:] for l in e["depart"].splitlines() if l.startswith("def ")}
        assert not any(f"def {n}(" in e["exemple"]["python"] for n in noms)


def test_stat_01_s01_positionnement():
    with lab("statistique"):
        q = c.charger_seance("stat-01/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{150 / 3000:.0%}".replace("%", " %")
    assert q[1]["options"][q[1]["reponse"]] == f"{9 / 12:.2f}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == str(1 + 0 + 2 + 0)


def test_stat_01_s01_fiche_chiffres():
    """Les chiffres des exemples et exercices de la fiche, recalculés."""
    assert isclose(sum([12, 12, 6, 6, 3, 9]) / 12, 4) and isclose(3 / 4, 0.75)
    assert sorted([1, 2, 2, 4, 5])[2] == 2 and isclose(sum([1, 2, 2, 4, 5]) / 5, 2.8) and isclose(sum([1, 2, 2, 4, 10]) / 5, 3.8)
    assert isclose(250 / 10000, 0.025) and isclose(300 / 12000, 0.025)
    assert round(30 * 9 / 5 + 32) == 86 and round(15 * 9 / 5 + 32) == 59 and round(86 / 59, 2) == 1.46
    e = sum([12, 6, 3, 9, 12]) / 12
    assert isclose(e, 3.5) and round(4 / e, 2) == 1.14 and isclose(4 / 5, 0.8) and isclose(3 / 5, 0.6)
    assert 500 + 500 + 400 + 600 + 300 == 2300 and 500 + 400 + 600 + 300 == 1800
    # Calendar-year 2026 earned exposure of annual policies written on these dates (months covered in 2026).
    mois = {(2025, 7): 6, (2025, 10): 9, (2026, 1): 12, (2026, 4): 9, (2026, 7): 6}
    for (an, m), attendu in mois.items():
        debut = (an - 2026) * 12 + (m - 1)          # months from 1 Jan 2026 to the start of cover
        couvert = min(debut + 12, 12) - max(debut, 0)
        assert couvert == attendu
    expo = sum(mois.values()) / 12
    assert isclose(expo, 3.5) and round(3 / expo, 3) == 0.857 and isclose(3 / 5, 0.6)


def test_stat_02_s01_positionnement():
    with lab("statistique"):
        q = c.charger_seance("stat-02/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{150 / 300:.0%}".replace("%", " %")
    assert q[1]["options"][q[1]["reponse"]] == f"{(0.5 + 1 + 1.5) / 3:g}"
    assert q[2]["options"][q[2]["reponse"]] == str(len(list(combinations("ABC", 2))))


def test_stat_02_s01_fiche_chiffres():
    """Les chiffres de la fiche S02, recalculés par énumération."""
    from math import comb, factorial
    moy = lambda v: sum(v) / len(v)
    assert factorial(4) == 24 and comb(4, 2) == 6 and comb(10, 3) == 120 and comb(4, 3) == 4
    # Section 5 and example 3: groups of 3 among the 4 clients.
    trios = [moy(g) for g in combinations([0, 1, 2, 5], 3)]
    assert isclose(moy(trios), 2) and isclose(max(trios) - min(trios), 5 / 3)
    paires = [moy(g) for g in combinations([0, 1, 2, 5], 2)]
    assert isclose(max(paires) - min(paires), 3) and moy([0, 1, 2]) == 1
    # Example 2: e-mail file without the client with 3 claims.
    v = [0, 0, 1, 1, 3]
    assert comb(5, 2) == 10 and isclose(moy([moy(g) for g in combinations(v, 2)]), moy(v))
    assert isclose(moy([moy(g) for g in combinations(v[:4], 2)]) - moy(v), -0.5)
    # Exercises 3 and 4.
    assert comb(6, 2) == 15 and comb(5, 3) == 10 == comb(5, 2)
    w = [1, 2, 3, 6]
    assert isclose(moy([moy(g) for g in combinations(w, 2)]), 3) and isclose(moy([moy(g) for g in combinations(w[:3], 2)]) - 3, -1)
    # Exercise 5: online form and inverse response-rate weighting.
    mec, cont = 400 / 2, 1600 / 10
    assert mec + cont == 360 and round(mec / (mec + cont) * 100, 1) == 55.6 and round(mec / (mec + cont) * 100 - 20, 1) == 35.6
    assert isclose(800 / 2 / (800 / 2 + 3200 / 10), mec / (mec + cont))
    assert isclose(mec * 2 / (mec * 2 + cont * 10), 0.2)

def test_stat_03_s01_positionnement():
    with lab("statistique"):
        q = c.charger_seance("stat-03/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{(360 + 80) / 1000:g}".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == f"{(3 * 4 + 2) / 4:g}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == f"{(21 + 19 + 20 + 20) / 4:g}"


def test_stat_03_s01_fiche_chiffres():
    """Les chiffres de la fiche S03, recalculés."""
    pond = lambda m, w: sum(a * b for a, b in zip(m, w)) / sum(w)
    # Confounder: app and night driving; prevention option and age.
    assert isclose(80 * 0.05 + 20 * 0.20, 8) and isclose(20 * 0.05 + 80 * 0.20, 17)
    assert isclose(160 * 0.05 + 40 * 0.15, 14) and isclose(40 * 0.05 + 160 * 0.15, 26)
    assert isclose(14 / 200, 0.07) and isclose(26 / 200, 0.13)
    # Non-response: example 2 and exercise 4.
    assert isclose(pond([4.5, 2.5], [600, 400]), 3.7) and round(pond([4.5, 2.5], [360, 80]), 2) == 4.14
    assert isclose(80 / 400, 0.2) and isclose(360 / 600, 0.6)
    assert isclose(pond([3.8, 2.6], [420, 60]), 3.65) and isclose(pond([3.8, 2.6], [700, 300]), 3.44) and isclose(480 / 1000, 0.48)
    # Break in series.
    assert round(220 / 210 - 1, 3) == 0.048 and round(500 / 480 - 1, 3) == 0.042 and round(480 / 220 - 1, 2) == 1.18
    # Scales.
    a, b = [20.4, 19.7, 20.2, 19.7], [21.0, 21.1, 20.9, 21.0]
    assert isclose(sum(a) / 4, 20) and isclose(sum(b) / 4, 21)
    assert isclose(max(abs(x - 20) for x in a), 0.4) and isclose(max(abs(x - 21) for x in b), 0.1)
    assert isclose(sum([21.2, 20.9, 21.1, 20.8]) / 4, 21)

def test_stat_05_s01_positionnement():
    with lab("statistique"):
        q = c.charger_seance("stat-05/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{500 * 0.2:g}"
    assert q[1]["options"][q[1]["reponse"]] == f"{1.2 * 0.9:g}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == f"{7.5 / 100:g}".replace(".", ",")


def test_stat_05_s01_fiche_chiffres():
    """Les chiffres de la fiche S05, recalculés."""
    from math import prod, sqrt
    assert isclose(prod([1.2, 0.9]), 1.08) and isclose(prod([1.1, 0.9]), 0.99) and round(1 / 1.08 - 1, 3) == -0.074
    assert isclose((6 - 8) / 8, -0.25) and isclose(prod([1.1, 1.1]), 1.21) and isclose(prod([0.8, 1.2]), 0.96)
    assert isclose(1.05 ** 3, 1.157625) and isclose(400 * 0.8, 320) and isclose(320 / 0.8, 400)
    assert isclose(1000 * 45 / 9000, 5) and isclose(1000 * 18 / 2400, 7.5) and isclose(2.5 / 5, 0.5)
    assert isclose(1000 * 30 / 10000, 3) and isclose(1000 * 9 / 1500, 6)
    assert isclose(2420 / 2000, 1.21) and isclose(sqrt(1.21), 1.1) and round(2000 * 1.105 ** 2) == 2442
    assert isclose((2420 - 1900) / (2000 - 1900), 5.2) and isclose((98 - 95) / (96 - 95), 3) and round(98 / 96, 2) == 1.02
    f = prod(1 + t for t in [0.2, -0.1, 0.05])
    assert isclose(500 * f, 567) and round(f - 1, 4) == 0.134 and round(f ** (1 / 3) - 1, 4) == 0.0428

def test_stat_06_s01_positionnement():
    with lab("statistique"):
        q = c.charger_seance("stat-06/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{6 / 20:g}".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == f"{0.1 / 40:g}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == "Non"


def test_stat_06_s01_fiche_chiffres():
    """Les chiffres de la fiche S06, recalculés."""
    quantile = lambda q, a, b, fa, f: a + (q - fa) / f * (b - a)
    assert [x / 50 for x in (30, 12, 6, 2)] == [0.6, 0.24, 0.12, 0.04]
    f = [x / 20 for x in (6, 8, 4, 2)]
    assert isclose(sum(fi * w for fi, w in zip([0.03, 0.04, 0.01, 0.0025], [10, 10, 20, 40])), 1)
    assert isclose(quantile(0.5, 10, 20, f[0], f[1]), 15)
    assert [x / 40 for x in (22, 10, 6, 2)] == [0.55, 0.25, 0.15, 0.05]
    v, bornes = [1, 3, 4, 4.9, 5, 6, 7, 9.9, 10, 12, 15, 19], [0, 5, 10, 20]
    assert [sum(bornes[i] <= x < bornes[i + 1] for x in v) for i in range(3)] == [4, 4, 4]
    assert round((1 / 3) / 5, 3) == 0.067 and round((1 / 3) / 10, 3) == 0.033
    assert isclose(70 / 400 / 7, 0.025) and isclose(200 / 400 / 20, 0.025) and round(130 / 400 / 30, 4) == 0.0108
    cum = [0.45, 0.75, 0.95, 1]
    assert round(quantile(0.5, 1000, 2000, 0.45, 0.30), 2) == 1166.67 and isclose(quantile(0.9, 2000, 5000, 0.75, 0.20), 4250)
    assert [round(b - a, 2) for a, b in zip([0] + cum[:-1], cum)] == [0.45, 0.30, 0.20, 0.05]

def test_proba_01_s01_positionnement():
    with lab("probabilites"):
        q = c.charger_seance("proba-01/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{1 - 0.55 - 0.30 - 0.04:.2f}".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == "1/6" and Fraction(6, 36) == Fraction(1, 6)
    assert q[2]["options"][q[2]["reponse"]] == str(len({2, 4, 6} | {5, 6}))


def test_proba_01_s01_fiche_chiffres():
    """Les chiffres de la fiche P01, recalculés."""
    des = [(i, j) for i in range(1, 7) for j in range(1, 7)]
    proba = lambda cond: Fraction(sum(1 for d in des if cond(d)), 36)
    assert proba(lambda d: sum(d) == 7) == Fraction(1, 6) and proba(lambda d: sum(d) == 12) == Fraction(1, 36)
    assert 1 - proba(lambda d: sum(d) == 2) == Fraction(35, 36)
    assert proba(lambda d: sum(d) == 8) == Fraction(5, 36) and proba(lambda d: sum(d) <= 10) == Fraction(11, 12)
    assert isclose((1 - 0.4) / 5, 0.12) and isclose(2 * 0.12 + 0.4, 0.64)
    assert isclose(1 - 0.7 - 0.2 - 0.02, 0.08)
    c_ = 1 / sum(Fraction(1, 2) ** k for k in range(4))
    assert c_ == Fraction(8, 15) and 1 - c_ == Fraction(7, 15)
    assert c_ * Fraction(1, 2) + c_ * Fraction(1, 4) == Fraction(2, 5)
    assert sorted({2, 4, 6} & {5, 6}) == [6] and sorted({2, 4, 6} | {5, 6}) == [2, 4, 5, 6]


def test_proba_02_s01_positionnement():
    with lab("probabilites"):
        q = c.charger_seance("proba-02/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(4 * 3 * 2 * 1)
    assert q[1]["options"][q[1]["reponse"]] == str(720 // 6)
    assert q[2]["options"][q[2]["reponse"]] == f"{36 / 120:g}".replace(".", ",")


def test_proba_02_s01_fiche_chiffres():
    """Les chiffres de la fiche P02, recalculés."""
    from math import perm
    assert 26 * 26 * 10 ** 3 == 676_000 and 26 * 26 * perm(10, 3) == 486_720
    assert perm(8, 3) == 336 and comb(8, 3) == 56 and comb(8, 5) == 56
    assert comb(10, 3) == 120 and comb(4, 2) * comb(6, 1) == 36
    assert [comb(4, k) * comb(6, 3 - k) for k in range(4)] == [20, 60, 36, 4]
    assert 4 * 5 * 3 == 60 and perm(6, 6) == 720 and perm(7, 2) == 42
    assert comb(12, 4) == 495 and perm(12, 4) == 11_880
    assert comb(52, 5) == 2_598_960 and comb(13, 5) == 1287 and round(1287 / 2_598_960, 6) == 0.000495
    assert comb(20, 5) == 15_504 and comb(16, 5) == 4368 and comb(4, 2) * comb(16, 3) == 3360
    assert round(4368 / 15_504, 4) == 0.2817 and round(1 - 4368 / 15_504, 4) == 0.7183 and round(3360 / 15_504, 4) == 0.2167
    assert 36 ** 6 == 2_176_782_336 and perm(36, 6) == 1_402_410_240


def test_proba_03_s01_positionnement():
    with lab("probabilites"):
        q = c.charger_seance("proba-03/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{0.60 + 0.45 - 0.30:.2f}".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == f"{1 - 0.42:.2f}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == str(5 ** 3)


def test_proba_03_s01_fiche_chiffres():
    """Les chiffres de la fiche P03, recalculés."""
    def tous_differents(n, jours=365):
        p = Fraction(1)
        for i in range(n):
            p *= Fraction(jours - i, jours)
        return p
    assert 1 - Fraction(5 ** 3, 6 ** 3) == Fraction(91, 216) and 1 - Fraction(5 ** 4, 6 ** 4) == Fraction(671, 1296)
    assert round(float(1 - Fraction(671, 1296)), 3) == 0.482
    assert round(float(tous_differents(23)), 4) == 0.4927 and round(float(1 - tous_differents(23)), 4) == 0.5073
    assert round(float(1 - tous_differents(22)), 3) == 0.476 and comb(23, 2) == 253
    assert round(float(tous_differents(30)), 4) == 0.2937 and 365 - 29 == 336
    assert 1 - tous_differents(3, 12) == Fraction(17, 72) == Fraction(408, 1728)
    triple = [0.6, 0.45, 0.2, 0.3, 0.1, 0.08, 0.05]
    a, b, c_, ab, ac, bc, abc = triple
    assert isclose(a + b + c_ - ab - ac - bc + abc, 0.82) and isclose(a - ab - ac + abc, 0.25)
    assert isclose(0.35 + 0.5 - 0.15, 0.7) and isclose(0.4 + 0.3 - 0.55, 0.15)
    union = 0.28 + 0.07 + 0.05 - 0.06 - 0.04 - 0.02 + 0.01
    assert isclose(union, 0.29) and isclose(0.28 - 0.06 - 0.04 + 0.01, 0.19)
    assert isclose(0.07 - 0.06 - 0.02 + 0.01, 0, abs_tol=1e-12) and isclose(0.05 - 0.04 - 0.02 + 0.01, 0, abs_tol=1e-12)


def test_proba_04_s01_positionnement():
    with lab("probabilites"):
        q = c.charger_seance("proba-04/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{0.03 / 0.2:.2f}".replace(".", ",")
    assert Fraction(4, 52) * Fraction(3, 51) == Fraction(12, 2652) == Fraction(1, 221)
    assert q[1]["options"][q[1]["reponse"]].startswith("12/2652")
    assert q[2]["options"][q[2]["reponse"]] == f"{0.5 + 0.4 - 0.2:.1f}".replace(".", ",")


def test_proba_04_s01_fiche_chiffres():
    """Les chiffres de la fiche P04, recalculés."""
    F = Fraction
    assert F(13, 52) * F(12, 51) * F(11, 50) == F(11, 850) == F(1716, 132600)
    assert F(comb(4, 2), comb(52, 2)) == F(1, 221) and comb(52, 2) == 1326
    assert isclose(60 / 800, 0.075) and isclose(0.2 * 0.15 + 0.8 * 0.075, 0.09)
    assert F(16, 20) * F(15, 19) == F(12, 19) == F(comb(16, 2), comb(20, 2))
    assert 2 * F(4, 20) * F(16, 19) == F(32, 95) and round(32 / 95, 3) == 0.337
    assert isclose(0.9 * 0.8 * 0.95, 0.684) and round(1 - 0.95 ** 10, 4) == 0.4013 and round(0.95 ** 10, 4) == 0.5987
    assert isclose(0.1 / 0.25, 0.4) and isclose(0.1 / 0.5, 0.2) and isclose(0.4 * 0.5, 0.2)
    assert 48 * 47 * 46 == 103_776 and 52 * 51 * 50 == 132_600 and round(103_776 / 132_600, 4) == 0.7826
    assert isclose(18 / 120, 0.15) and isclose(19 / 380, 0.05) and isclose(37 / 500, 0.074)
    assert isclose(0.9 ** 3, 0.729) and isclose(3 * 0.1 * 0.9 * 0.9, 0.243) and isclose(0.05 / 0.1 ** 3, 50)
    assert 16 * 15 * 14 == 3360 and 20 * 19 * 18 == 6840 and round(3360 / 6840, 3) == 0.491 and isclose(0.8 ** 3, 0.512)


def test_proba_05_s01_positionnement():
    with lab("probabilites"):
        q = c.charger_seance("proba-05/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{0.4 * 0.5 + 0.6 * 0.2:.2f}".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == f"environ {0.05 / 0.105:.3f}".replace(".", ",")
    assert Fraction(50, 105) == Fraction(10, 21) and q[2]["reponse"] == 0


def test_proba_05_s01_fiche_chiffres():
    """Les chiffres de la fiche P05, recalculés."""
    def bayes(priors, vraisemblances):
        chemins = [p * v for p, v in zip(priors, vraisemblances)]
        return sum(chemins), [x / sum(chemins) for x in chemins]
    p_s, post = bayes([0.5, 0.3, 0.2], [0.05, 0.10, 0.25])
    assert isclose(p_s, 0.105) and [round(x, 3) for x in post] == [0.238, 0.286, 0.476]
    p_plus, (malade, _) = bayes([0.01, 0.99], [0.9, 0.05])
    assert isclose(p_plus, 0.0585) and round(malade, 3) == 0.154 and isclose(malade, 90 / 585)
    assert round(malade, 4) == 0.1538 and round(bayes([malade, 1 - malade], [0.9, 0.05])[1][0], 3) == 0.766
    assert round(0.01 * 0.81 / (0.01 * 0.81 + 0.99 * 0.0025), 3) == 0.766
    assert isclose(bayes([0.4, 0.6], [0.5, 0.2])[0], 0.32) and isclose(bayes([0.4, 0.6], [0.5, 0.2])[1][0], 0.625)
    p_r, (u1, _) = bayes([0.5, 0.5], [3 / 5, 1 / 4])
    assert isclose(p_r, 0.425) and isclose(u1, 12 / 17)
    assert 200 * 0.95 == 190 and isclose(9800 * 0.04, 392) and round(190 / 582, 3) == 0.326
    assert round(bayes([190 / 582, 392 / 582], [0.95, 0.04])[1][0], 2) == 0.92
    p_s1, (_, mauvais) = bayes([0.7, 0.3], [0.1, 0.3])
    assert isclose(p_s1, 0.16) and isclose(mauvais, 0.5625) and isclose((1 - mauvais) * 0.1 + mauvais * 0.3, 0.2125)
    p_acc, post4 = bayes([0.1, 0.3, 0.4, 0.2], [0.08, 0.04, 0.02, 0.05])
    assert isclose(p_acc, 0.038) and [round(x, 3) for x in post4] == [0.211, 0.316, 0.211, 0.263]


def test_math_01_s01_positionnement():
    with lab("mathematiques"):
        q = c.charger_seance("math-01/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(240 // 5)
    assert q[1]["options"][q[1]["reponse"]] == str(3 + 5 + 7 + 9)
    assert q[2]["options"][q[2]["reponse"]] == str(6 ** 2)


def test_math_01_s01_fiche_chiffres():
    """Les chiffres de la fiche M01, recalculés."""
    F = Fraction
    assert F(12, 18) == F(2, 3) and F(1, 4) + F(1, 6) == F(5, 12) and F(2, 3) * F(9, 4) == F(3, 2)
    assert F(18, 240) == F(3, 40) and isclose(3 / 40, 0.075)
    assert isclose(2.4 * 6.5, 15.6) and 240_000 * 650 == 156_000_000
    assert isclose(1.1 * 40 + 5 * 3, 59) and isclose(59 / 5, 11.8) and isclose(1.1 * 8 + 3, 11.8)
    assert F(45, 60) == F(3, 4) and F(1, 3) + F(1, 4) == F(7, 12) and F(3, 5) / F(9, 10) == F(2, 3)
    assert isclose(7.50 / 3 * 5, 12.50) and 20 + 2 * 20 == 60
    assert isclose(5.2 * 3.8, 19.76) and isclose(0.00052 * 3_800_000, 1976)
    assert sum(range(1, 21)) == 210 and sum(4 * i - 3 for i in range(1, 21)) == 780 and sum(range(11, 21)) == 155
    assert sum(200 + 4 * i for i in range(1, 51)) == 15_100 and sum(range(1, 51)) == 1275 and 200 + 4 * 25.5 == 302
    assert sum(3 * i + 2 for i in range(1, 11)) == 185 and isclose(4.5e4 * 2e-3, 90)


def test_math_02_s01_positionnement():
    with lab("mathematiques"):
        q = c.charger_seance("math-02/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(2 * 3 + 1)
    assert q[1]["options"][q[1]["reponse"]] == "10⁵"
    assert q[2]["options"][q[2]["reponse"]] == str(round(200 * 1.10))


def test_math_02_s01_fiche_chiffres():
    """Les chiffres de la fiche M02, recalculés."""
    from math import log, exp
    assert (600 - 400) / (45 - 25) == 10 and 400 - 10 * 25 == 150 and 10 * 35 + 150 == 500
    assert isclose(1.04 ** 10, 1.480244, abs_tol=1e-6) and round(2000 * 1.04 ** 10, 2) == 2960.49
    assert round(log(2) / log(1.07), 2) == 10.24 and round(72 / 7, 2) == 10.29
    assert 1.07 ** 10 < 2 < 1.07 ** 11
    assert (-4 - 4) / (3 + 1) == -2 and 4 - (-2) * (-1) == 2
    assert round(log(10), 4) == 2.3026 and round(log(9), 4) == 2.1972
    assert round(log(50) / 2, 4) == 1.956 and round(log(1.5) / log(1.03), 2) == 13.72
    assert round(2500 * 1.06 ** 5, 2) == 3345.56 and round(log(2) / log(1.06), 2) == 11.9
    assert round(1.2 ** 0.25 - 1, 4) == 0.0466
    assert round(1000 * 1.05 ** 10, 2) == 1628.89 and round(log(2) / log(1.05), 2) == 14.21
    assert isclose((log(1157.625) - log(1000)) / 3, log(1.05)) and isclose(exp(log(1.05)) - 1, 0.05)
    assert round(log(1.5) / log(1.05), 2) == 8.31 and 1000 * 1.05 ** 8 < 1500


def test_math_03_s01_positionnement():
    with lab("mathematiques"):
        q = c.charger_seance("math-03/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str((8 - 2) // (3 - 1))
    assert q[1]["options"][q[1]["reponse"]] == "x⁵"
    assert q[2]["options"][q[2]["reponse"]] == str(4 * 6 // 2)


def test_math_03_s01_fiche_chiffres():
    """Les chiffres de la fiche M03, recalculés."""
    from math import exp, log, sqrt

    def trap(f, a, b, n):
        h = (b - a) / n
        return h * ((f(a) + f(b)) / 2 + sum(f(a + i * h) for i in range(1, n)))

    sq = lambda x: x ** 2
    assert isclose(((3 + 0.1) ** 2 - 9) / 0.1, 6.1) and isclose(((3 + 0.01) ** 2 - 9) / 0.01, 6.01)
    assert 3 ** 2 - 6 * 3 + 10 == 1 and 3 * 2 ** 2 - 3 == 9 and 2 ** 3 - 3 * 2 == 2 and 9 * 2 - 16 == 2
    C = lambda q: 2 * q ** 2 - 40 * q + 500
    assert C(10) == 300 and C(9) == C(11) == 302
    assert (2 ** 3 + 2) - 0 == 10 and 12 * 1 - 2 == 10 and 3 ** 2 - 4 * 3 + 1 == -2 and 2 * 3 - 8 == -2
    assert (9 + 3) - (1 + 1) == 10 and round(exp(1) - 1, 4) == 1.7183 and round(log(4), 4) == 1.3863
    assert trap(sq, 0, 2, 2) == 3 and trap(sq, 0, 2, 4) == 2.75 and round(8 / 3 - 2.75, 4) == -0.0833
    assert isclose(0.01 * 10 ** 2, 1) and isclose(0.01 * 5 ** 2, 0.25) and round(sqrt(50), 3) == 7.071
    g = lambda x: exp(-x * x)
    assert round(trap(g, 0, 1, 4), 5) == 0.74298 and round(trap(g, 0, 1, 1000), 5) == 0.74682
    assert abs((log(2.001) - log(1.999)) / 0.002 - 0.5) < 1e-7
    assert isclose(0.5 * sum(sq(i * 0.5) for i in range(4)), 1.75)


def test_math_04_s01_positionnement():
    with lab("mathematiques"):
        q = c.charger_seance("math-04/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == "3x²"
    assert q[1]["options"][q[1]["reponse"]] == "x²"
    assert q[2]["options"][q[2]["reponse"]] == "1"


def test_math_04_s01_fiche_chiffres():
    """Les chiffres de la fiche M04, recalculés."""
    from math import exp, log, factorial

    t3 = 1 + 0.2 + 0.02 + 0.2 ** 3 / 6
    assert round(t3, 6) == 1.221333 and round(exp(0.2), 6) == 1.221403
    assert round((exp(0.2) - t3) / exp(0.2) * 100, 4) == 0.0057 and round(0.2 ** 4 / 24, 6) == 0.000067
    assert 6 * 3 ** 2 == 54 and 24 + 24 + 6 == 54 and factorial(5) == 120 and factorial(4) == 24
    assert round(log(5) / 2, 4) == 0.8047 and 8 / 6 == 4 / 3
    t = 0.1 - 0.005 + 0.001 / 3
    assert round(t, 6) == 0.095333 and round(log(1.1), 6) == 0.09531 and round(t - log(1.1), 6) == 0.000023
    assert isclose(1 + 5 * 0.02 + 10 * 0.02 ** 2, 1.104) and round(1.02 ** 5, 6) == 1.104081
    assert round(log(1.04), 6) == 0.039221 and round((log(1.04) - 0.0392) / log(1.04) * 100, 3) == 0.053
    assert round(1 - exp(-1), 4) == 0.6321 and round(log(1.03), 6) == 0.029559
    assert round((log(1.03) - 0.02955) / log(1.03) * 100, 2) == 0.03
    assert round(sum(1 / factorial(k) for k in range(6)), 6) == 2.716667
    assert round(sum(1 / factorial(k) for k in range(11)), 7) == 2.7182818
    assert round((exp(0.1) - 1.105) / exp(0.1) * 100, 4) == 0.0155
    assert isclose(sum(0.5 ** k for k in range(4)), 1.875) and isclose(sum(0.1 ** k for k in range(4)), 1.111)


def test_math_05_s01_positionnement():
    with lab("mathematiques"):
        q = c.charger_seance("math-05/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"x = {(11 - 2) // 3}"
    assert q[1]["options"][q[1]["reponse"]] == str(1 * 4 + 2 * 5 + 3 * 6)
    assert q[2]["options"][q[2]["reponse"]] == "x = 3 et y = 2" and 3 + 2 == 5 and 3 - 2 == 1


def test_math_05_s01_fiche_chiffres():
    """Les chiffres de la fiche M05, recalculés."""
    def mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

    def det(A):
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]

    def cramer(A, w):
        d = det(A)
        return [(A[1][1] * w[0] - A[0][1] * w[1]) / d, (A[0][0] * w[1] - A[1][0] * w[0]) / d]

    A = [[3, 1], [2, 4]]
    assert mul(A, A) == [[11, 7], [14, 18]] and det(A) == 10 and cramer(A, [7, 18]) == [1, 4]
    assert det([[2, 5], [1, 3]]) == 1 and det([[2, 4], [1, 2]]) == 0
    a, b = [[1, 2], [0, 1]], [[2, 0], [1, 3]]
    assert mul(a, b) == [[4, 6], [1, 3]] and mul(b, a) == [[2, 4], [1, 5]] and det(mul(a, b)) == 6
    assert mul([[2, 1], [5, 3]], [[3, -1], [-5, 2]]) == [[1, 0], [0, 1]]
    assert cramer([[2, 1], [1, 3]], [900, 950]) == [350, 200]
    assert mul([[1, 2, 3], [4, 5, 6]], [[1], [0], [2]]) == [[7], [16]]
    assert det([[4, 2], [6, 3]]) == 0 and det([[5, -2], [3, 1]]) == 11 and det([[0.5, 0], [0, 4]]) == 2
    inv = [[0.6, -0.7], [-0.2, 0.4]]
    assert all(isclose(x, y, abs_tol=1e-12) for r, s_ in zip(mul([[4, 7], [2, 6]], inv), [[1, 0], [0, 1]]) for x, y in zip(r, s_))
    assert cramer([[1, 2], [3, -1]], [8, 3]) == [2, 3] and det([[1, 2], [3, -1]]) == -7
    P = [[0.9, 0.1], [0.3, 0.7]]
    y1 = mul([[800, 200]], P)[0]
    assert all(isclose(x, y) for x, y in zip(y1, [780, 220]))
    P2 = mul(P, P)
    assert all(isclose(x, y) for r, s_ in zip(P2, [[0.84, 0.16], [0.48, 0.52]]) for x, y in zip(r, s_))
    assert all(isclose(x, y) for x, y in zip(mul([[800, 200]], P2)[0], [768, 232]))
    assert all(isclose(x, y) for x, y in zip(cramer([[-0.1, 0.3], [1, 1]], [0, 1000]), [750, 250]))
    assert all(isclose(x, y) for x, y in zip(mul([[750, 250]], P)[0], [750, 250]))
    assert mul(A, [[1, 0], [0, 1]]) == A and [3 * 1 + 1 * 4, 2 * 1 + 4 * 4] == [7, 18]


def test_a0_s01_positionnement():
    with lab("actuariat"):
        q = c.charger_seance("a0/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(round(0.05 * 400))
    assert q[1]["options"][q[1]["reponse"]] == f"{round(0.3 * 10)} €"
    assert q[2]["options"][q[2]["reponse"]] == str(round(30 / 0.75))


def test_a0_s01_fiche_chiffres():
    """Les chiffres de la fiche A0, recalculés."""
    pp = lambda p, c: sum(a * b for a, b in zip(p, c))
    ded = lambda x, d: max(x - d, 0)
    assert isclose(pp([0.06, 0.02], [150, 600]), 21) and isclose(pp([0.06, 0.02], [100, 550]), 17)
    assert isclose(17 / 0.8, 21.25) and isclose(30 / 0.75, 40) and 2000 * 17 == 34000
    assert isclose(pp([0.03, 0.10], [500, 120]), 27) and isclose(pp([0.03, 0.10], [ded(500, 100), ded(120, 100)]), 14)
    assert isclose(14 / 0.7, 20) and isclose(14 * 1.3, 18.2) and round(4.2 / 18.2 * 100) == 23
    assert isclose(pp([0.04, 0.01], [300, 900]), 21) and [ded(x, 75) for x in (40, 120, 500)] == [0, 45, 425]
    assert min(ded(500, 75), 400) == 400 and isclose(45 / 0.75, 60) and isclose(1 - 40 / 50, 0.2)
    assert isclose(pp([0.08, 0.005], [1500, 40000]), 320) and isclose(pp([0.08, 0.005], [1200, 39700]), 294.5)
    assert round(294.5 / 0.75, 2) == 392.67 and 5000 * 294.5 == 1472500
    assert isclose(pp([0.06, 0.02], [50, 500]), 13) and isclose(50 * (0.06 + 0.02), 4)
    assert isclose(2000 * 0.06, 120) and isclose(2000 * 0.02, 40)


def test_a3_s01_positionnement():
    with lab("actuariat"):
        q = c.charger_seance("a3/s01")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{950 / 1000:.2f}".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == "−0,3"
    assert q[2]["options"][q[2]["reponse"]] == f"{0 * 0.2 + 1 * 0.5 + 2 * 0.3:.1f}".replace(".", ",")


def test_a3_s01_fiche_chiffres():
    """Les chiffres de la fiche A3 s01, recalculés."""
    import math
    K, S, G, C = 1000450.59, 0.999106875782, 0.999549614043, 1.103798111448
    l = lambda x: K * S ** x * G ** (C ** x)
    e = lambda x: sum(l(x + k) / l(x) for k in range(1, 116 - x + 1))
    mu = lambda x: -math.log(S) - math.log(G) * math.log(C) * C ** x
    assert [round(l(x)) for x in (65, 66, 67, 68, 75)] == [716046, 695175, 672905, 649211, 445496]
    assert round(e(65), 3) == 12.316 and round(e(40), 3) == 32.138 and round(e(66), 3) == 11.686
    assert isclose(l(66) / l(65) * (1 + e(66)), e(65)) and round(mu(65), 4) == 0.0282 and round(mu(75), 4) == 0.0742
    assert round(math.log(2) / math.log(C)) == 7 and round((672905 - 649211) / 716046, 4) == 0.0331
    assert round(672905 / 716046, 4) == 0.9398 and round(1 - 649211 / 716046, 4) == 0.0933
    assert round(math.exp(-0.2), 4) == 0.8187 and isclose(1 / 0.02, 50) and round(math.exp(-0.25), 4) == 0.7788
    toy = [100, 90, 60, 20, 0]
    e0 = sum(toy[1:]) / 100
    assert isclose(e0, 1.7) and isclose(0.9 * (1 + (60 + 20) / 90), 1.7)
    assert round(70 / 950, 4) == 0.0737 and isclose((950 + 880 + 780) / 1000, 2.61)
    integrale = 0.0005 * 10 + 0.00003 * 1.1 ** 50 * (1.1 ** 10 - 1) / math.log(1.1)
    assert round(0.0005 + 0.00003 * 1.1 ** 50, 5) == 0.00402 and round(integrale, 4) == 0.0639
    assert round(math.exp(-integrale), 4) == 0.9381


def test_a3_s02_positionnement():
    with lab("actuariat"):
        q = c.charger_seance("a3/s02")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{100 / 1.05 ** 2:.2f} €".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == f"{30 / 1000:.2f}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == f"{0.5 * 0.9 + 0.5 * 0.81:.3f}".replace(".", ",")


def test_a3_s02_fiche_chiffres():
    """Les chiffres de la fiche A3 s02, recalculés."""
    K, S, G, C = 1000450.59, 0.999106875782, 0.999549614043, 1.103798111448
    l = lambda x: K * S ** x * G ** (C ** x)

    def term(x, n, i):
        v = 1 / (1 + i)
        return sum(v ** (k + 1) * (l(x + k) - l(x + k + 1)) / l(x) for k in range(n))

    endow = lambda x, n, i: (1 + i) ** -n * l(x + n) / l(x)
    A = lambda x, i: term(x, 116 - x, i)
    assert round(endow(65, 10, 0.025), 4) == 0.4860 and round(term(65, 10, 0.025), 4) == 0.3274
    assert round(A(65, 0.025), 4) == 0.7310 and round(A(40, 0.025), 4) == 0.4605 and round(A(75, 0.025), 4) == 0.8304
    assert isclose(term(65, 10, 0.025) + endow(65, 10, 0.025) * A(75, 0.025), A(65, 0.025))
    assert round(A(65, 0.01), 4) == 0.8781 and round(A(65, 1.025 ** 2 - 1), 4) == 0.5504
    assert round(A(65, 1.025 ** 2 - 1) - A(65, 0.025) ** 2, 4) == 0.0161 and round(term(65, 3, 0.025), 4) == 0.0888
    assert round(50000 * endow(65, 10, 0.025)) == 24302 and round(50000 * 1.025 ** -10, -1) == 39060
    assert round(100000 * A(65, 0.025)) == 73096 and round(100000 * A(65, 0.01)) == 87812
    v = 1 / 1.05
    q = [0.1, 0.3, 0.4, 0.2]
    A0 = sum(v ** (k + 1) * p for k, p in enumerate(q))
    A20 = sum(v ** (2 * k + 2) * p for k, p in enumerate(q))
    A1 = v * 30 / 90 + v ** 2 * 40 / 90 + v ** 3 * 20 / 90
    assert round(v * 0.1 + v * v * 0.3, 4) == 0.3673 and round(v * v * 0.6, 4) == 0.5442
    assert round(A0, 4) == 0.8774 and round(A1, 4) == 0.9125 and isclose(v * (0.1 + 0.9 * A1), A0)
    assert round(A20, 4) == 0.7714 and round(A20 - A0 ** 2, 4) == 0.0015 and round((A20 - A0 ** 2) ** 0.5, 4) == 0.0387
    assert round(50000 * 0.8 * 1.03 ** -10) == 29764 and round(100000 * 0.02 / 1.04, 2) == 1923.08
    t3 = (20 * v + 30 * v * v) / 1000
    assert round(t3, 4) == 0.0463 and round(v * v * 0.95, 4) == 0.8617 and round(t3 + v * v * 0.95, 4) == 0.9079


# --- Chiffres recalculés ---------------------------------------------------------------------------------------

def test_stat_01_s01_calcul():
    calc = _etape("statistique", "stat-01/s01", "calcul")
    expo = [_nombre(x) for x in calc["donnees"]["lignes"][0][1:]]
    sin = [_nombre(x) for x in calc["donnees"]["lignes"][1][1:]]
    attendu = {"exposition": sum(expo), "sinistres": sum(sin), "frequence": sum(sin) / sum(expo),
               "part": sum(1 for x in sin if x > 0) / len(sin)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-6), champ["cle"]


def test_stat_01_s01_quiz():
    q = _etape("statistique", "stat-01/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{150 / 3000:.0%}".replace("%", " %")
    assert isclose(68 / 50, 1.36) and isclose(20 * 9 / 5 + 32, 68) and isclose(10 * 9 / 5 + 32, 50)
    assert q[3]["options"][q[3]["reponse"]] == f"environ {2 / 3.5:.2f}".replace(".", ",")


def test_proba_01_s01_calcul():
    calc = _etape("probabilites", "proba-01/s01", "calcul")
    p = [_nombre(x) for x in calc["donnees"]["lignes"][0][1:] if x != "$c$"]
    c_ = 1 - sum(p)
    loi = {0: 0.55, 1: 0.30, 2: c_, 3: 0.04}
    assert [_nombre(x) for x in calc["donnees"]["lignes"][0][1:] if x != "$c$"] == [loi[0], loi[1], loi[3]]
    attendu = {"c": c_, "au_moins_1": 1 - loi[0], "au_plus_1": loi[0] + loi[1], "un_ou_deux": loi[1] + loi[2]}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_proba_01_s01_quiz():
    q = _etape("probabilites", "proba-01/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(len({(a, b) for a in "PF" for b in "PF"}))
    assert q[1]["options"][q[1]["reponse"]] == "{1, 2, 3}"
    assert q[2]["options"][q[2]["reponse"]] == f"{(1 - 0.4) / 5:.2f}".replace(".", ",")
    couples = [(i, j) for i in range(1, 7) for j in range(1, 7)]
    assert Fraction(sum(1 for i, j in couples if i + j == 12), 36) == Fraction(1, 36) and q[3]["options"][q[3]["reponse"]] == "1/36"


def test_math_01_s01_calcul():
    calc = _etape("mathematiques", "math-01/s01", "calcul")
    x = [_nombre(v) for v in calc["donnees"]["lignes"][0][1:]]
    attendu = {"somme": sum(x), "carres": sum(v * v for v in x), "lineaire": sum(2 * v - 1 for v in x),
               "gauss": sum(range(1, 101))}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_math_01_s01_quiz():
    q = _etape("mathematiques", "math-01/s01", "quiz")["questions"]
    f = Fraction(12, 18)
    assert q[0]["options"][q[0]["reponse"]] == f"{f.numerator}/{f.denominator}"
    assert q[1]["options"][q[1]["reponse"]] == f"{240 / 5 * 8:.0f} €"
    assert 10 ** 3 * Fraction(1, 10 ** 5) == Fraction(1, 100) and q[2]["options"][q[2]["reponse"]] == "10⁻²"
    assert q[3]["options"][q[3]["reponse"]] == str(sum(2 * i + 1 for i in range(1, 5)))


def test_excel_2_02_s01_calcul():
    calc = _etape("excel", "xl-2-02/s01", "calcul")
    cellules = calc["donnees"]["lignes"][0][1:]
    nombres = [_nombre(x) for x in cellules if x != "(vide)"]  # MOYENNE ignores blank cells
    attendu = {"somme": sum(nombres), "moyenne": sum(nombres) / len(nombres), "min": min(nombres), "max": max(nombres)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]
    assert "13\\,700 / 6 \\approx 2\\,283{,}33" in calc["solution"] and isclose(13700 / 6, 2283.33, abs_tol=0.005)


def test_excel_2_02_s01_quiz():
    q = _etape("excel", "xl-2-02/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(7 + 11 + 6)
    assert q[1]["options"][q[1]["reponse"]] == str((10 + 20 + 30) // 3)
    d = [450, 120, 380, 95, 210]
    assert q[2]["options"][q[2]["reponse"]] == str(max(d) - min(d))
    assert q[3]["options"][q[3]["reponse"]] == "<code>=SOMME(B2:B9)</code>"


# --- Séances 2 (24/12/2026) ------------------------------------------------------------------------------------

def test_stat_02_s01_calcul():
    from itertools import combinations
    calc = _etape("statistique", "stat-02/s01", "calcul")
    x = [_nombre(v) for v in calc["donnees"]["lignes"][0][1:]]
    vraie = sum(x) / len(x)
    hasard = [sum(p) / 2 for p in combinations(x, 2)]
    telephone = [sum(p) / 2 for p in combinations(x[:3], 2)]  # D, le dernier client, ne répond jamais
    attendu = {"vraie": vraie, "paires": len(hasard), "moy_hasard": sum(hasard) / len(hasard),
               "moy_telephone": sum(telephone) / len(telephone),
               "biais": sum(telephone) / len(telephone) - vraie}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_stat_02_s01_quiz():
    q = _etape("statistique", "stat-02/s01", "quiz")["questions"]
    biais = round((150 / 300 - 500 / 2000) * 100)
    assert q[2]["options"][q[2]["reponse"]] == f"{biais} points"
    assert isclose(300 / 600, 150 / 300) and q[3]["options"][q[3]["reponse"]] == f"reste de {biais} points"


def test_proba_02_s01_calcul():
    from math import perm
    calc = _etape("probabilites", "proba-02/s01", "calcul")
    n, k, f = (int(_nombre(l[1])) for l in calc["donnees"]["lignes"])
    attendu = {"bureau": perm(n, 2), "comites": comb(n, k), "classements": perm(f, f),
               "proba_awa": comb(n - 1, k - 1) / comb(n, k)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_proba_02_s01_quiz():
    from math import perm
    q = _etape("probabilites", "proba-02/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(3 * 4 * 2)
    assert q[1]["options"][q[1]["reponse"]] == str(perm(5, 5))
    assert q[2]["options"][q[2]["reponse"]] == str(comb(8, 3)) and str(perm(8, 3)) in q[2]["options"]
    assert q[3]["options"][q[3]["reponse"]] == f"{10 ** 4:,}".replace(",", " ")
    assert f"{perm(10, 4):,}".replace(",", " ") in q[3]["options"] and str(comb(10, 4)) in q[3]["options"]


def test_math_02_s01_calcul():
    from math import log
    calc = _etape("mathematiques", "math-02/s01", "calcul")
    connus = [_nombre(v) for v in calc["donnees"]["lignes"][0][1:4]]
    assert all(isclose(v, 1000 * 1.05 ** i) for i, v in enumerate(connus))
    n3 = 1000 * 1.05 ** 3
    attendu = {"n3": n3, "pente": (n3 - 1000) / 3, "doublement": log(2) / log(1.05), "log": log(n3 / 1000)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-6), champ["cle"]


def test_math_02_s01_quiz():
    from math import log, log10
    q = _etape("mathematiques", "math-02/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str((17 - 5) // (6 - 2))
    assert 2 ** 3 * 2 ** 4 == 2 ** 7 and q[1]["options"][q[1]["reponse"]] == "2⁷"
    assert isclose(log(8) - log(2), log(4)) and q[2]["options"][q[2]["reponse"]] == "ln 4"
    assert q[3]["options"][q[3]["reponse"]] == f"x ≈ {log(20):.2f}".replace(".", ",")
    assert f"x ≈ {log10(20):.2f}".replace(".", ",") in q[3]["options"]


def test_excel_2_01_s01_calcul():
    calc = _etape("excel", "xl-2-01/s01", "calcul")
    b2, c2, d2 = (_nombre(x) for x in calc["donnees"]["lignes"][0][1:])
    # Priorité d'Excel : signe moins, puis %, puis ^, puis * et /, puis + et -, de gauche à droite.
    attendu = {"f1": b2 * (1 + c2), "f2": b2 * 1 + c2, "f3": b2 / d2 * 2, "f4": 2 ** d2 / 4, "f5": (-d2) ** 2 + b2}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]
    assert "-16 + 240 = 224" in calc["solution"] and -(d2 ** 2) + b2 == 224


def test_excel_2_01_s01_quiz():
    q = _etape("excel", "xl-2-01/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(2 + 3 * 4)
    assert q[1]["options"][q[1]["reponse"]] == str(int(10 - 4 / 2))
    assert q[2]["options"][q[2]["reponse"]] == str((-3) ** 2)
    assert isclose(150 * (1 + 0.10), 165) and q[3]["options"][q[3]["reponse"]] == "<code>=B2*(1+C2)</code>"


# --- Séances 3 (24/12/2026) ------------------------------------------------------------------------------------

def test_stat_03_s01_calcul():
    calc = _etape("statistique", "stat-03/s01", "calcul")
    groupes = [[_nombre(x) for x in ligne[1:]] for ligne in calc["donnees"]["lignes"]]
    clients = sum(g[0] for g in groupes)
    repondants = sum(g[1] for g in groupes)
    moy_rep = sum(g[1] * g[2] for g in groupes) / repondants
    moy_pond = sum(g[0] * g[2] for g in groupes) / clients
    attendu = {"taux": repondants / clients, "repondants": moy_rep, "ponderee": moy_pond, "ecart": moy_rep - moy_pond}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-6), champ["cle"]


def test_stat_03_s01_quiz():
    q = _etape("statistique", "stat-03/s01", "quiz")["questions"]
    assert q[2]["options"][q[2]["reponse"]] == f"environ {round((500 / 480 - 1) * 100)} %"
    assert f"environ {round((500 / 220 - 1) * 100)} %" in q[2]["options"] and f"environ {round((480 / 220 - 1) * 100)} %" in q[2]["options"]
    pesees = [21.2, 20.9, 21.1, 20.8]
    assert q[3]["options"][q[3]["reponse"]] == f"{round(sum(pesees) / 4 - 20)} kg"
    assert f"{max(pesees) - min(pesees):.1f} kg".replace(".", ",") in q[3]["options"]


def test_proba_03_s01_calcul():
    calc = _etape("probabilites", "proba-03/s01", "calcul")
    a, b, ab = (_nombre(x) for x in calc["donnees"]["lignes"][0][1:])
    union = a + b - ab
    attendu = {"union": union, "aucun": 1 - union, "auto_seul": a - ab, "exactement_un": (a - ab) + (b - ab)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_proba_03_s01_quiz():
    from math import perm
    q = _etape("probabilites", "proba-03/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{0.5 + 0.4 - 0.2:.1f}".replace(".", ",")
    aucun = Fraction(5 ** 3, 6 ** 3)
    assert q[1]["options"][q[1]["reponse"]] == f"{(1 - aucun).numerator}/{(1 - aucun).denominator}"
    p23 = 1 - perm(365, 23) / 365 ** 23
    assert q[2]["options"][q[2]["reponse"]] == f"environ {p23:.2f}".replace(".", ",")
    assert f"environ {23 / 365:.2f}".replace(".", ",") in q[2]["options"]
    assert q[3]["options"][q[3]["reponse"]] == f"{0.3 + 0.25:.2f}".replace(".", ",")


def test_math_03_s01_calcul():
    calc = _etape("mathematiques", "math-03/s01", "calcul")
    f = lambda x: 3 * x ** 2 - 4 * x + 1
    F = lambda x: x ** 3 - 2 * x ** 2 + x
    xs = [_nombre(v) for v in calc["donnees"]["entetes"][1:]]
    assert [f(x) for x in xs] == [_nombre(v) for v in calc["donnees"]["lignes"][0][1:]]
    d2 = 6 * 2 - 4
    attendu = {"derivee": d2, "ordonnee": f(2) - d2 * 2, "integrale": F(2) - F(0), "moyenne": (F(2) - F(0)) / 2}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_math_03_s01_quiz():
    q = _etape("mathematiques", "math-03/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == "4x³"
    assert q[1]["options"][q[1]["reponse"]] == f"{5 / 2:.1f}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == str(3 ** 2 - 0 ** 2)
    assert q[3]["options"][q[3]["reponse"]] == str(2 * 3 - 5) and f"−{-(3 ** 2 - 5 * 3)}" in q[3]["options"]


def test_excel_2_03_s01_calcul():
    calc = _etape("excel", "xl-2-03/s01", "calcul")
    cellules = calc["donnees"]["lignes"][0][1:]

    def est_nombre(x):  # une date est un nombre pour Excel ; « '18 » est du texte
        if x.count("/") == 2:
            return True
        try:
            _nombre(x)
            return True
        except ValueError:
            return False

    nb = sum(1 for x in cellules if est_nombre(x))
    nbval = sum(1 for x in cellules if x != "(vide)")
    attendu = {"nb": nb, "nbval": nbval, "vides": len(cellules) - nbval, "textes": nbval - nb}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_excel_2_03_s01_quiz():
    q = _etape("excel", "xl-2-03/s01", "quiz")["questions"]
    plage = [4, "congé", None, 7, 3]
    assert q[0]["options"][q[0]["reponse"]] == str(sum(isinstance(x, int) for x in plage))
    assert q[1]["options"][q[1]["reponse"]] == str(sum(x is not None for x in plage))


# --- Séances 4 (24/12/2026) ------------------------------------------------------------------------------------

def test_stat_05_s01_calcul():
    calc = _etape("statistique", "stat-05/s01", "calcul")
    t0, t1, prime, vols, motos = 6, 7.5, 500, 27, 6000
    lignes = [l[1] for l in calc["donnees"]["lignes"]]
    assert lignes[0] == "6 % puis 7,5 %" and lignes[1] == "+20 % puis −10 %" and lignes[2] == "27 pour 6 000 motos"
    finale = prime * 1.2 * 0.9
    attendu = {"points": t1 - t0, "evolution": (t1 - t0) / t0 * 100, "prime": finale,
               "globale": (finale / prime - 1) * 100, "taux": 1000 * vols / motos}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_stat_05_s01_quiz():
    q = _etape("statistique", "stat-05/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{(5 - 4) / 4:.0%}".replace("%", " %")
    assert q[1]["options"][q[1]["reponse"]] == f"+{round((1.2 * 0.9 - 1) * 100)} %"
    assert q[2]["options"][q[2]["reponse"]] == f"{1000 * 27 / 6000:.1f}".replace(".", ",")
    assert q[3]["options"][q[3]["reponse"]] == f"{(98 - 95) // (96 - 95)} fois"


def test_proba_04_s01_calcul():
    calc = _etape("probabilites", "proba-04/s01", "calcul")
    (j_s, j_n, j_t), (a_s, a_n, a_t), (t_s, t_n, total) = ([int(_nombre(x)) for x in l[1:]] for l in calc["donnees"]["lignes"])
    assert j_s + j_n == j_t and a_s + a_n == a_t and j_s + a_s == t_s and j_t + a_t == total
    attendu = {"p_s": t_s / total, "s_sachant_j": j_s / j_t, "j_sachant_s": j_s / t_s, "produit": (t_s / total) * (j_t / total)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-6), champ["cle"]
    assert not isclose(j_s / total, attendu["produit"])


def test_proba_04_s01_quiz():
    q = _etape("probabilites", "proba-04/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{0.12 / 0.4:.1f}".replace(".", ",")
    f = Fraction(4, 52) * Fraction(3, 51)
    assert q[1]["options"][q[1]["reponse"]] == f"{f.numerator}/{f.denominator}"
    assert q[2]["options"][q[2]["reponse"]] == f"{0.3 * 0.5:.2f}".replace(".", ",")


def test_math_04_s01_calcul():
    from math import exp, log, e
    calc = _etape("mathematiques", "math-04/s01", "calcul")
    x, y = 0.1, 0.05
    attendu = {"taylor_e": 1 + x + x ** 2 / 2, "erreur": exp(x) - (1 + x + x ** 2 / 2), "taylor_ln": y - y ** 2 / 2,
               "integrale": e - 1}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-6), champ["cle"]
    assert isclose(log(1.05), 0.048790, abs_tol=1e-6) and isclose(x ** 3 / 6, 0.000167, abs_tol=1e-6)


def test_math_04_s01_quiz():
    from math import exp
    q = _etape("mathematiques", "math-04/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == "1 + x + x²/2"
    assert q[1]["options"][q[1]["reponse"]] == "0,02"
    assert q[2]["options"][q[2]["reponse"]] == "3e³ˣ"
    assert q[3]["options"][q[3]["reponse"]] == f"0 et {2 ** 2}" and isclose(exp(4) - 1, 53.6, abs_tol=0.05)


def test_excel_2_04_s01_calcul():
    calc = _etape("excel", "xl-2-04/s01", "calcul")
    primes, ages, sinistres = ([int(_nombre(x)) for x in l[1:]] for l in calc["donnees"]["lignes"])
    majorees = [p * 1.1 if d > 0 else p for p, d in zip(primes, sinistres)]
    attendu = {"remise": sum(1 for a, d in zip(ages, sinistres) if a >= 25 and d == 0),
               "revoir": sum(1 for a, d in zip(ages, sinistres) if d >= 1 or a < 21),
               "ligne3": majorees[1], "total": sum(majorees)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_excel_2_04_s01_quiz():
    q = _etape("excel", "xl-2-04/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == ("Oui" if 10 >= 10 else "Non")
    assert q[1]["options"][q[1]["reponse"]] == ("VRAI" if (5 > 3 and 2 > 4) else "FAUX")
    assert q[2]["options"][q[2]["reponse"]] == ("VRAI" if (5 > 3 or 2 > 4) else "FAUX")
    assert "ET(C2&gt;=25;D2=0)" in q[3]["options"][q[3]["reponse"]]


# --- Séances 5 (24/12/2026) ------------------------------------------------------------------------------------

def test_stat_06_s01_calcul():
    calc = _etape("statistique", "stat-06/s01", "calcul")
    bornes = [(0, 10), (10, 20), (20, 40), (40, 80)]
    assert calc["donnees"]["entetes"][1:] == [f"[{a} ; {b}[" for a, b in bornes]
    n = [int(_nombre(x)) for x in calc["donnees"]["lignes"][0][1:]]
    f = [x / sum(n) for x in n]
    attendu = {"freq2": f[1], "cumul2": f[0] + f[1], "dens3": f[2] / (40 - 20), "dens4": f[3] / (80 - 40),
               "part20": f[2] + f[3]}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_stat_06_s01_quiz():
    q = _etape("statistique", "stat-06/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{12 / 50:.2f}".replace(".", ",")
    assert 30 / 10 > 40 / 20 and q[2]["options"][q[2]["reponse"]].startswith("[0 ; 10[")


def test_proba_05_s01_calcul():
    calc = _etape("probabilites", "proba-05/s01", "calcul")
    parts, sachant = ([_nombre(x) for x in l[1:]] for l in calc["donnees"]["lignes"])
    assert isclose(sum(parts), 1)
    chemins = [p * s for p, s in zip(parts, sachant)]
    ps = sum(chemins)
    attendu = {"p_s": ps, "risque": chemins[2] / ps, "prudent": chemins[0] / ps, "pas_s": 1 - ps}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-6), champ["cle"]


def test_proba_05_s01_quiz():
    q = _etape("probabilites", "proba-05/s01", "quiz")["questions"]
    pa = 0.4 * 0.5 + 0.6 * 0.2
    assert q[0]["options"][q[0]["reponse"]] == f"{pa:.2f}".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == f"{0.2 / pa:.3f}".replace(".", ",")
    ppv = 0.01 * 0.9 / (0.01 * 0.9 + 0.99 * 0.05)
    assert q[2]["options"][q[2]["reponse"]] == f"environ {ppv:.2f}".replace(".", ",")


def test_math_05_s01_calcul():
    calc = _etape("mathematiques", "math-05/s01", "calcul")
    (_, a, b, e), (_, c, d, f) = ([int(_nombre(x)) for x in l] for l in calc["donnees"]["lignes"])
    det = a * d - b * c
    x, y = (d * e - b * f) / det, (a * f - c * e) / det
    assert isclose(a * x + b * y, e) and isclose(c * x + d * y, f)
    attendu = {"det": det, "x": x, "y": y, "a2_21": c * a + d * c}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_math_05_s01_quiz():
    q = _etape("mathematiques", "math-05/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == str(2 * 3 - 5 * 1)
    assert q[1]["options"][q[1]["reponse"]] == "2 × 4"
    A, B = [[1, 1], [0, 1]], [[1, 0], [1, 1]]
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert mul(A, B) == [[2, 1], [1, 1]] and mul(B, A) == [[1, 1], [1, 2]]


def test_excel_2_05_s01_calcul():
    calc = _etape("excel", "xl-2-05/s01", "calcul")
    valeurs = [_nombre(x) for x in calc["donnees"]["lignes"][0][1:]]
    primes, total, taux = valeurs[:5], valeurs[5], valeurs[6]
    assert sum(primes) == total
    attendu = {"d2": primes[0] / total, "d5": primes[3] / total, "e6": primes[4] * (1 + taux),
               "somme_e": sum(p * (1 + taux) for p in primes)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_excel_2_05_s01_quiz():
    q = _etape("excel", "xl-2-05/s01", "quiz")["questions"]
    assert q[0]["options"][q[0]["reponse"]] == "<code>=C4/$C$7</code>"
    assert q[1]["options"][q[1]["reponse"]] == "<code>=$A3*C$1</code>"
    assert q[2]["options"][q[2]["reponse"]] == "4"


# --- E5.01 Tableaux croisés dynamiques : chiffres recalculés depuis la table de contrats de chaque séance.
def _xl5_table(sid):
    calc = _etape("excel", f"xl-5-01/{sid}", "calcul")
    lignes = [(l[1], l[2], l[3], _nombre(l[4]), _nombre(l[5])) for l in calc["donnees"]["lignes"]]
    return calc, lignes


def _xl5_verifie(calc, attendu, tol=1e-3):
    assert {c["cle"] for c in calc["champs"]} == set(attendu)
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=tol), champ["cle"]


def _xl5_somme(lignes, col, **filtres):
    idx = {"date": 0, "region": 1, "produit": 2}
    return sum(l[col] for l in lignes if all(f(l[idx[k]]) if callable(f) else l[idx[k]] == f for k, f in filtres.items()))


def test_excel_5_01_s01_calcul():
    calc, t = _xl5_table("s01")
    _xl5_verifie(calc, {"nord": _xl5_somme(t, 3, region="Nord"), "sud": _xl5_somme(t, 3, region="Sud"),
                        "est": _xl5_somme(t, 3, region="Est"), "total": _xl5_somme(t, 3),
                        "nb_nord": sum(1 for l in t if l[1] == "Nord")})
    q = _etape("excel", "xl-5-01/s01", "quiz")["questions"]
    assert q[1]["options"][q[1]["reponse"]] == f"{_xl5_somme(t, 4):,.0f} €".replace(",", " ")
    nord_auto = _xl5_somme(t, 3, region="Nord", produit="Auto")
    assert q[3]["options"][q[3]["reponse"]] == f"{nord_auto:,.0f} €".replace(",", " ")


def test_excel_5_01_s02_calcul():
    calc, t = _xl5_table("s02")
    mois = {m: _xl5_somme(t, 4, date=lambda d, m=m: d[5:7] == m) for m in ("01", "02", "03")}
    _xl5_verifie(calc, {"jan": mois["01"], "fev": mois["02"], "mar": mois["03"],
                        "part_fev": 100 * mois["02"] / _xl5_somme(t, 4)})


def test_excel_5_01_s03_calcul():
    calc, t = _xl5_table("s03")
    ratio = {m: 100 * _xl5_somme(t, 4, date=lambda d, m=m: d[5:7] == m) / _xl5_somme(t, 3, date=lambda d, m=m: d[5:7] == m)
             for m in ("01", "02", "03")}
    _xl5_verifie(calc, {"jan": ratio["01"], "fev": ratio["02"], "mar": ratio["03"],
                        "total": 100 * _xl5_somme(t, 4) / _xl5_somme(t, 3)})
    nord = _xl5_somme(t, 4, region="Nord") / _xl5_somme(t, 3, region="Nord")
    assert round(100 * nord, 1) == 32.1
    q = _etape("excel", "xl-5-01/s03", "quiz")["questions"]
    assert q[1]["options"][q[1]["reponse"]] == "32,1 %"
    lignes_nord = [l[4] / l[3] for l in t if l[1] == "Nord"]
    assert round(100 * sum(lignes_nord) / len(lignes_nord), 1) == 27.1  # piège : moyenne des ratios


def test_excel_5_01_s04_calcul():
    calc, t = _xl5_table("s04")
    f = dict(produit="Auto", date=lambda d: d[5:7] in ("02", "03"))
    _xl5_verifie(calc, {"nord": _xl5_somme(t, 3, region="Nord", **f), "sud": _xl5_somme(t, 3, region="Sud", **f),
                        "est": _xl5_somme(t, 3, region="Est", **f), "total": _xl5_somme(t, 3, **f),
                        "sin": _xl5_somme(t, 4, **f)})
    assert sum(1 for l in t if l[2] in ("Auto", "Santé")) == 6


def test_excel_5_01_s05_calcul():
    calc, t = _xl5_table("s05")
    regions = {l[1] for l in t}
    sante = {l[1] for l in t if l[2] == "Santé"}
    _xl5_verifie(calc, {"barres": len(regions), "haute": max(_xl5_somme(t, 4, region=r) for r in regions),
                        "barres_sante": len(sante), "sud_sante": _xl5_somme(t, 4, region="Sud", produit="Santé")})


def test_excel_5_01_s06_calcul():
    calc, t = _xl5_table("s06")
    assert len(t) == 9 and calc["donnees"]["lignes"][-1][0] == "P-209"
    avant = t[:8]
    _xl5_verifie(calc, {"avant": _xl5_somme(avant, 3), "est": _xl5_somme(t, 3, region="Est"),
                        "total": _xl5_somme(t, 3), "plage": _xl5_somme(avant, 3)})
    q = _etape("excel", "xl-5-01/s06", "quiz")["questions"]
    assert q[2]["options"][q[2]["reponse"]] == f"{_xl5_somme(t, 3, region='Est'):,.0f} €".replace(",", " ")


# --- Niveau 1 d'Excel (JG, 25/12/2026 : le site Excel migré dans le parcours) : chiffres recalculés.
def _xl1(n):
    calc = _etape("excel", f"xl-1-0{n}/s01", "calcul")
    return calc, {c["cle"]: c["valeur"] for c in calc["champs"]}


def _colonne(lettres):
    k = 0
    for c in lettres:
        k = 26 * k + ord(c) - 64
    return k


def _plage(adresse):
    (c1, l1), (c2, l2) = [re.fullmatch(r"([A-Z]+)(\d+)", x).groups() for x in adresse.split(":")]
    return _colonne(c2) - _colonne(c1) + 1, int(l2) - int(l1) + 1


def test_excel_1_01_calcul():
    calc, v = _xl1(1)
    assert v == {"col_d5": _colonne("D"), "ligne_d5": 5, "col_b3": _colonne("B"), "somme": 10 + 20 + 30}


def test_excel_1_02_calcul():
    calc, v = _xl1(2)
    cols, lignes = _plage("A1:G10")
    assert v == {"cols": cols, "lignes": lignes, "cellules": cols * lignes, "b2d6": _plage("B2:D6")[0] * _plage("B2:D6")[1]}
    q = _etape("excel", "xl-1-02/s01", "quiz")["questions"]
    assert q[2]["options"][q[2]["reponse"]] == str(_plage("A1:C4")[0] * _plage("A1:C4")[1])


def test_excel_1_03_calcul():
    calc, v = _xl1(3)
    assert calc["donnees"]["lignes"][1][2] == "Stylo" and calc["donnees"]["lignes"][1][3] == "45"
    assert v == {"apres": 46, "annule": 45, "colonnes": len(calc["donnees"]["entetes"]), "lignes": 1 + 9}


def test_excel_1_04_calcul():
    calc, v = _xl1(4)
    assert isclose(v["a"], 0.05 * 100) and isclose(v["b"], 5 * 100) and isclose(v["c"], 0.15 * 100) and isclose(v["d"], 2.3456 * 100)


def test_excel_1_05_calcul():
    calc, v = _xl1(5)
    serie = lambda a, b, k: a + (k - 1) * (b - a)
    assert v == {"a5": serie(1, 2, 5), "b6": serie(5, 10, 6), "visibles": 7 - 1, "donnees": 7}


def test_excel_1_06_calcul():
    calc, v = _xl1(6)
    assert isclose(v["brut"], 3 * 4.50) and isclose(v["taux"], 3 * 4.50 * 1.10)
    assert isclose(v["e2"], 12 * 4.90) and isclose(v["f2"], 12 * 4.90 * 1.10, abs_tol=0.005)


def test_excel_1_07_calcul():
    calc, v = _xl1(7)
    lignes = [(_nombre(l[3]), _nombre(l[4]), _nombre(l[5])) for l in calc["donnees"]["lignes"]]
    nets = [q * p * (1 - r) for q, p, r in lignes]
    assert isclose(v["brut2"], lignes[0][0] * lignes[0][1])
    for cle, net in zip(("net2", "net3", "net4"), nets):
        assert isclose(v[cle], round(net, 2), abs_tol=1e-9), cle


def test_excel_2_06_s01_calcul():
    """=SI(C=0;0;B/C) ligne par ligne, et la fausse parade =B2/(C2+1)."""
    calc = _etape("excel", "xl-2-06/s01", "calcul")
    lignes = [[_nombre(x) for x in l[1:]] for l in calc["donnees"]["lignes"]]
    si = [0 if c == 0 else b / c for b, c in lignes]
    attendu = {"l2": si[0], "l3": si[1], "l4": si[2], "faux": lignes[0][0] / (lignes[0][1] + 1)}
    for champ in calc["champs"]:
        assert isclose(champ["valeur"], attendu[champ["cle"]], abs_tol=1e-9), champ["cle"]


def test_excel_niveaux_2_a_4_fiches_sans_ancien_site():
    """JG, 25/12/2026 : chaque leçon migrée a sa fiche autonome, et plus aucun renvoi vers l'ancien site Excel."""
    import yaml
    racine = c.RACINE / "contenus" / "excel"
    plan = yaml.safe_load((racine / "parcours.yaml").read_text(encoding="utf-8"))
    for domaine in plan["domaines"]:
        for module in domaine["modules"]:
            if module.get("seances"):
                assert not module.get("ressources"), module["id"]
    for fichier in racine.rglob("xl-[234]-*/s01.yaml"):
        texte = fichier.read_text(encoding="utf-8")
        assert "Actu-Basics-Excel/" not in texte, fichier
        if "/en/" not in str(fichier):
            assert yaml.safe_load(texte)["fiche"]["statut"] == "prete", fichier


def _xl3(k):
    calc = _etape("excel", f"xl-3-0{k}/s01", "calcul")
    return calc, {ch["cle"]: ch["valeur"] for ch in calc["champs"]}


def _xl3_ventes(calc):
    """Lignes (conseiller, région, produit, prime) de la table commune du Niveau 3."""
    return [(l[1], l[2], l[3], _nombre(l[4])) for l in calc["donnees"]["lignes"]]


def test_excel_3_01_calcul():
    calc, v = _xl3(1)
    t = _xl3_ventes(calc)
    ordre = sorted(t, key=lambda r: -r[3])
    auto = [r[3] for r in t if r[2] == "Auto"]
    assert v == {"rang": [r[0] for r in ordre].index("Farid") + 1, "visibles": len(auto), "sous_total": sum(auto), "somme": sum(r[3] for r in t)}


def test_excel_3_02_calcul():
    calc, v = _xl3(2)
    p = [r[3] for r in _xl3_ventes(calc)]
    assert isclose(v["awa"], p[0] * 0.05) and isclose(v["commissions"], sum(x * 0.05 for x in p))
    assert v["total"] == sum(p) + 2200 and v["lignes"] == len(p) + 1


def test_excel_3_03_calcul():
    calc, v = _xl3(3)
    p = [r[3] for r in _xl3_ventes(calc)]
    assert v == {"sup3000": sum(x > 3000 for x in p), "sup3500": sum(x > 3500 for x in p), "inf2000": sum(x < 2000 for x in p), "sup2900": sum(x >= 2900 for x in p)}


def test_excel_3_04_calcul():
    calc, v = _xl3(4)
    vals = [_nombre(l[1].replace("−", "-")) for l in calc["donnees"]["lignes"]]
    ok = [x for x in vals if x == int(x) and 0 <= x <= 50]
    assert v == {"valides": len(ok), "cercles": len(vals) - len(ok), "somme": sum(ok)}


def test_excel_3_05_calcul():
    calc, v = _xl3(5)
    t = _xl3_ventes(calc)
    total = sum(r[3] for r in t)
    part = lambda reg: 100 * sum(r[3] for r in t if r[1] == reg) / total
    assert abs(v["nord"] - part("Nord")) <= 0.01 and abs(v["est"] - part("Est")) <= 0.01 and abs(v["sud"] - part("Sud")) <= 0.01
    assert v["rapport"] == (4100 - 1400) / (1500 - 1400)


def test_excel_3_06_calcul():
    calc, v = _xl3(6)
    lignes = [(l[0], l[2]) for l in calc["donnees"]["lignes"]]
    nombres = [_nombre(p) for _, p in lignes if not p.startswith("'")]
    uniques = list(dict.fromkeys(lignes))
    assert v == {"somme_avant": sum(nombres), "nb_avant": len(nombres), "lignes_apres": len(uniques), "total_apres": sum(_nombre(p.lstrip("'")) for _, p in uniques)}


def _xl4(k):
    calc = _etape("excel", f"xl-4-0{k}/s01", "calcul")
    return calc, {ch["cle"]: ch["valeur"] for ch in calc["champs"]}


def _xl4_primes(calc):
    """Code -> prime de la liste des conseillers (E4.01, E4.02)."""
    return {l[1]: _nombre(l[3]) for l in calc["donnees"]["lignes"]}


def test_excel_4_01_calcul():
    calc, v = _xl4(1)
    p = _xl4_primes(calc)
    recherchex = lambda code, defaut=None: p.get(code, defaut)
    assert v == {"c03": recherchex("C03"), "c05": recherchex("C05"), "c09": recherchex("C09", 0), "somme": recherchex("C01") + recherchex("C04")}


def test_excel_4_02_calcul():
    calc, v = _xl4(2)
    codes = [l[1] for l in calc["donnees"]["lignes"]]
    primes = [_nombre(l[3]) for l in calc["donnees"]["lignes"]]
    equiv = lambda x, plage: plage.index(x) + 1
    assert v == {"index2": primes[1], "equiv": equiv("C04", codes), "duo": primes[equiv("C05", codes) - 1], "pos": equiv(4100, primes)}


def _xl4_contrats(calc):
    return [(l[1], _nombre(l[2])) for l in calc["donnees"]["lignes"]]


def test_excel_4_03_calcul():
    calc, v = _xl4(3)
    t = _xl4_contrats(calc)
    auto = [p for prod, p in t if prod == "Auto"]
    assert v == {"auto": sum(auto), "nb_auto": len(auto), "auto1000": sum(p for p in auto if p >= 1000),
                 "nb1500": sum(p >= 1500 for _, p in t), "moyenne": sum(auto) / len(auto)}


def test_excel_4_04_calcul():
    calc, v = _xl4(4)
    refs = [l[1] for l in calc["donnees"]["lignes"]]
    assert v == {"nbcar": len(refs[0]), "annee": int(refs[1][4:8]), "numero": int(refs[0][-4:]), "somme": sum(int(r[-4:]) for r in refs)}


def test_excel_4_05_calcul():
    import calendar
    from datetime import date
    calc, v = _xl4(5)
    serie_2026 = int(calc["donnees"]["lignes"][0][1])
    j, m, a = map(int, calc["donnees"]["lignes"][1][1].split("/"))
    effet = date(a, m, j)
    fin = calendar.monthrange(a, m)[1]
    assert v == {"serie": serie_2026 + (effet - date(2026, 1, 1)).days, "jours": (date(a + 1, m, j) - effet).days, "fin": fin, "reste": fin - j}


def test_excel_4_06_calcul():
    calc, v = _xl4(6)
    t = _xl4_contrats(calc)
    auto = sorted((p for prod, p in t if prod == "Auto"), reverse=True)
    assert v == {"unique": len({prod for prod, _ in t}), "filtre": len(auto), "premier": auto[0], "dernier": auto[-1]}


# --- E6.01 Power Query : chiffres recalculés depuis les fichiers d'exercice servis (contenus/excel/fichiers/n6-*.csv).
def _xl6_csv(nom):
    import csv
    chemin = c.RACINE / "contenus" / "excel" / "fichiers" / nom
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter=";"))


def _xl6_contrats(*mois):
    lignes = []
    for m in mois:
        lignes += [dict(zip(t[0], r)) for t in [_xl6_csv(f"n6-contrats-2026-{m}.csv")] for r in t[1:] if r]
    for l in lignes:
        l["Prime"] = int(l["Prime"])
    return lignes


def _xl6_regions():
    t = _xl6_csv("n6-conseillers.csv")
    return {r[0]: r[2] for r in t[1:]}


def _xl6_valeurs(sid):
    calc = _etape("excel", f"xl-6-01/{sid}", "calcul")
    return {ch["cle"]: ch["valeur"] for ch in calc["champs"]}


def test_excel_6_01_fichiers_fr_en_concordent():
    for m in ("01", "02", "03", "04"):
        a, b = _xl6_csv(f"n6-contrats-2026-{m}.csv"), _xl6_csv(f"n6-policies-2026-{m}.csv")
        assert [(r[0], r[2], r[-1]) for r in a[1:]] == [(r[0], r[2], r[-1]) for r in b[1:]]
    assert [r[:2] for r in _xl6_csv("n6-conseillers.csv")[1:]] == [r[:2] for r in _xl6_csv("n6-advisors.csv")[1:]]


def test_excel_6_01_s01_calcul():
    brut = _xl6_csv("n6-brut-2026-01-avec-titre.csv")
    t = [dict(zip(brut[1], r)) for r in brut[2:]]
    assert _xl6_valeurs("s01") == {"lignes": len(t), "colonnes": len(brut[1]),
                                   "total": sum(int(l["Prime"]) for l in t),
                                   "sante": sum(int(l["Prime"]) for l in t if l["Produit"] == "Santé")}


def test_excel_6_01_s02_calcul():
    brut = _xl6_csv("n6-brut-2026-02.csv")
    vus, t = set(), []
    for r in brut[1:]:
        if any(r) and r[0] not in vus:
            vus.add(r[0])
            t.append((r[1].split("-")[1], int(r[2].replace("€", "").replace(" ", "").replace("\u202f", ""))))
    assert _xl6_valeurs("s02") == {"contrats": len(t), "total": sum(p for _, p in t),
                                   "auto": sum(p for prod, p in t if prod == "AUTO"),
                                   "sante": sum(p for prod, p in t if prod == "SANTE")}


def test_excel_6_01_s03_calcul():
    t = _xl6_contrats("01", "02", "03")
    cases = {(l["Produit"], l["Date"][3:5]) for l in t}
    mois = {m: sum(l["Prime"] for l in t if l["Date"][3:5] == m) for m in ("01", "02", "03")}
    assert _xl6_valeurs("s03") == {"lignes": len(cases), "janv": mois["01"], "fevr": mois["02"], "mars": mois["03"],
                                   "total": sum(mois.values())}


def test_excel_6_01_s04_calcul():
    t, reg = _xl6_contrats("02", "03"), _xl6_regions()
    par = {r: sum(l["Prime"] for l in t if reg[l["Code"]] == r) for r in ("Nord", "Sud", "Est")}
    absents = len(set(reg) - {l["Code"] for l in t})
    assert _xl6_valeurs("s04") == {"nord": par["Nord"], "sud": par["Sud"], "est": par["Est"], "absents": absents}


def test_excel_6_01_s05_calcul():
    t1, t = _xl6_contrats("01", "02", "03"), _xl6_contrats("01", "02", "03", "04")
    assert _xl6_valeurs("s05") == {"lignes_t1": len(t1), "total_t1": sum(l["Prime"] for l in t1), "lignes": len(t),
                                   "total": sum(l["Prime"] for l in t), "auto": sum(l["Prime"] for l in t if l["Produit"] == "Auto")}


def test_excel_6_01_s06_calcul():
    t = _xl6_contrats("01", "02", "03", "04")
    taille = lambda p: "Gros" if p >= 2000 else ("Moyen" if p >= 1000 else "Petit")
    total = sum(l["Prime"] for l in t)
    v = _xl6_valeurs("s06")
    assert v["nb_moyen"] == sum(1 for l in t if taille(l["Prime"]) == "Moyen")
    assert v["gros"] == sum(l["Prime"] for l in t if taille(l["Prime"]) == "Gros")
    assert v["petit"] == sum(l["Prime"] for l in t if taille(l["Prime"]) == "Petit")
    assert isclose(v["commission"], total * 0.08) and isclose(v["commission_10"], total * 0.10)


def test_a3_s03_positionnement():
    with lab("actuariat"):
        q = c.charger_seance("a3/s03")["etapes"][0]["questions"]
    assert q[0]["options"][q[0]["reponse"]] == f"{100 * (1 + 1 / 1.05 + 1 / 1.05 ** 2):.2f} €".replace(".", ",")
    assert q[1]["options"][q[1]["reponse"]] == f"{950 / 1000:.2f}".replace(".", ",")
    assert q[2]["options"][q[2]["reponse"]] == f"{0.05 / 1.05:.4f}".replace(".", ",")


def test_a3_s03_fiche_chiffres():
    """Les chiffres de la fiche A3 s03, recalculés."""
    K, S, G, C = 1000450.59, 0.999106875782, 0.999549614043, 1.103798111448
    l = lambda x: K * S ** x * G ** (C ** x)
    ad = lambda x, i, n=None: sum((1 + i) ** -k * l(x + k) / l(x) for k in range(116 - x if n is None else n))
    A = lambda x, i: sum((1 + i) ** -(k + 1) * (l(x + k) - l(x + k + 1)) / l(x) for k in range(116 - x))
    E = lambda x, n, i: (1 + i) ** -n * l(x + n) / l(x)
    d = 0.025 / 1.025
    assert round(ad(65, 0.025), 4) == 11.0306 and round(ad(40, 0.025), 4) == 22.1184 and round(ad(75, 0.025), 4) == 6.9547
    assert round(ad(65, 0.025, 10), 4) == 7.6504 and round(E(65, 10, 0.025) * ad(75, 0.025), 4) == 3.3802
    assert isclose(ad(65, 0.025, 10) + E(65, 10, 0.025) * ad(75, 0.025), ad(65, 0.025))
    assert isclose((1 - A(65, 0.025)) / d, ad(65, 0.025)) and round(d, 6) == 0.024390
    assert round(ad(65, 0.01), 4) == 12.3102 and round(ad(65, 0), 3) == 13.316
    assert round(ad(65, 0.025, 3), 4) == 2.8416 and round(ad(65, 0.025, 3) - 1 + E(65, 3, 0.025), 4) == 2.6836
    assert round(1 + 1 / 1.025 + 1 / 1.025 ** 2, 4) == 2.9274
    assert round(12000 * ad(65, 0.025)) == 132367 and round(12000 * ad(65, 0.01)) == 147722
    assert round(12000 * ad(65, 0.01)) - round(12000 * ad(65, 0.025)) == 15355
    assert round(200000 / ad(65, 0.025)) == 18131 and round(12000 * (ad(65, 0.025) - 1)) == 120367
    assert round(E(45, 20, 0.025), 4) == 0.4725 and round(E(45, 20, 0.025) * ad(65, 0.025), 4) == 5.2117
    assert round(12000 * E(45, 20, 0.025) * ad(65, 0.025)) == 62541
    j = 1.025 ** 2 - 1
    var_y = (A(65, j) - A(65, 0.025) ** 2) / d ** 2
    assert round(var_y, 2) == 27.11 and round(var_y ** 0.5, 2) == 5.21
    v = 1 / 1.05
    q = [0.1, 0.3, 0.4, 0.2]
    A0 = sum(v ** (k + 1) * p for k, p in enumerate(q))
    A20 = sum(v ** (2 * k + 2) * p for k, p in enumerate(q))
    a0 = 1 + v * 0.9 + v ** 2 * 0.6 + v ** 3 * 0.2
    assert round(a0, 4) == 2.5741 and isclose((1 - A0) / (0.05 / 1.05), a0) and round(1 + v * 0.9, 4) == 1.8571
    var = (A20 - A0 ** 2) / (0.05 / 1.05) ** 2
    assert round(var, 4) == 0.6604 and round(var ** 0.5, 4) == 0.8127
    ys = [sum(v ** j for j in range(k + 1)) for k in range(4)]
    assert isclose(sum(y * y * p for y, p in zip(ys, q)) - sum(y * p for y, p in zip(ys, q)) ** 2, var)
    assert [round(y, 4) for y in ys] == [1, 1.9524, 2.8594, 3.7232]
    assert round(1 + 0.98 / 1.04 + 0.95 / 1.04 ** 2, 4) == 2.8206 and round(100 * (1 + 0.98 / 1.04 + 0.95 / 1.04 ** 2), 2) == 282.06
    assert round(1 - 0.04 / 1.04 * 15, 4) == 0.4231
    assert round(A0, 7) == 0.8774225 and round(A20, 7) == 0.7713677 and round(A20 - A0 ** 2, 7) == 0.0014975


# --- E7.01 Les macros : réponses recalculées depuis les feuilles servies (contenus/excel/fichiers/n7-*.csv),
# avec la règle des macros du module n7-macros.bas (12 % dès 1 500 €, sinon 10 %).
def _xl7_feuille(nom):
    import csv
    with open(c.RACINE / "contenus" / "excel" / "fichiers" / nom, encoding="utf-8-sig", newline="") as f:
        t = list(csv.reader(f, delimiter=";"))
    return [(r[0], r[1], int(r[2])) for r in t[1:] if r]


def _xl7_comm(p):
    return round(p * (0.12 if p >= 1500 else 0.1))


def _xl7_valeurs(sid):
    return {ch["cle"]: ch["valeur"] for ch in _etape("excel", f"xl-7-01/{sid}", "calcul")["champs"]}


def test_excel_7_01_module_bas_contient_les_macros_citees():
    code = (c.RACINE / "contenus" / "excel" / "fichiers" / "n7-macros.bas").read_bytes().decode("cp1252")
    for nom in ("MiseEnForme", "VerifierIci", "Titre", "MiseEnForme2", "Commission1", "TotalNord", "TotalPrimes",
                "Commissions3", "TotalSud", "Classer", "RapportMensuel", "Effacer"):
        assert f"Sub {nom}()" in code, nom
    assert "0.12" in code and ">= 1500" in code


def test_excel_7_01_calculs():
    t5, t6, fev = _xl7_feuille("n7-contrats.csv"), _xl7_feuille("n7-contrats-6.csv"), _xl7_feuille("n7-fevrier.csv")
    assert _xl7_valeurs("s01")["total"] == sum(p for *_, p in t5) and _xl7_valeurs("s01")["ligne"] == len(t5) + 2
    v4 = _xl7_valeurs("s04")
    assert v4["commission1"] == t5[0][2] // 10 and v4["c4"] == t5[2][2] // 10
    assert v4["nord"] == t5[0][2] + t5[3][2] and v4["sud"] == t5[1][2] + t5[4][2]
    v5 = _xl7_valeurs("s05")
    assert v5["derniere"] == len(t6) + 1 and v5["tours"] == len(t6)
    assert v5["comm10"] == sum(p // 10 for *_, p in t5) and v5["comm3"] == sum(_xl7_comm(p) for *_, p in t6)
    assert v5["gros"] == sum(1 for *_, p in t6 if p >= 1500)
    v6 = _xl7_valeurs("s06")
    assert v6["total"] == sum(_xl7_comm(p) for *_, p in t6) == 1020
    assert v6["p402"] == _xl7_comm(t6[1][2]) and v6["p406"] == _xl7_comm(t6[5][2]) and v6["effacees"] == len(t6)
    q = _etape("excel", "xl-7-01/s06", "quiz")["questions"][3]
    assert q["options"][q["reponse"]] == f"{sum(_xl7_comm(p) for *_, p in fev)} €"
