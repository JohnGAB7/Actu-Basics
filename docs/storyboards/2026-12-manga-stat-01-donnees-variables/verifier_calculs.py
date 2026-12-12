"""Recalcule chaque nombre de la leçon « Données, variables, populations et échelles de mesure ».
Lancer : python verifier_calculs.py  (aucune dépendance). Échoue au premier écart."""
from statistics import mean, median

def ok(libelle, obtenu, attendu, tol=1e-9):
    assert abs(obtenu - attendu) <= tol, f"{libelle} : {obtenu} au lieu de {attendu}"
    print(f"OK  {libelle} = {obtenu:.6g}")

# Chapitre 1 : taux de sondage
ok("Ex. 1.1 taux de sondage 200/5000", 200 / 5000, 0.04)
ok("Ex. 1.3 taux de sondage 150/2400", 150 / 2400, 0.0625)

# Chapitre 2 : échelle d'intervalle (Celsius, Kelvin, Fahrenheit)
K = lambda c: c + 273.15
F = lambda c: 1.8 * c + 32
ok("10 °C en kelvins", K(10), 283.15)
ok("20 °C en kelvins", K(20), 293.15)
ok("rapport en kelvins 293,15/283,15", K(20) / K(10), 1.035317, 1e-6)
ok("10 °C en °F", F(10), 50)
ok("20 °C en °F", F(20), 68)
ok("30 °C en °F", F(30), 86)
ok("rapport en °F 68/50", F(20) / F(10), 1.36)
ok("écart 20-10 °C en °F", F(20) - F(10), 18)
ok("écart 30-20 °C en °F", F(30) - F(20), 18)
ok("rapport d'écarts en °C", (30 - 20) / (20 - 10), 1)
ok("rapport d'écarts en °F", (F(30) - F(20)) / (F(20) - F(10)), 1)
# Échelle de rapport : changement d'unité FCFA -> euros (parité fixe 655,957)
e = lambda x: x / 655.957
ok("300 000 FCFA en euros", e(300000), 457.347, 1e-3)
ok("150 000 FCFA en euros", e(150000), 228.674, 1e-3)
ok("rapport en euros", e(300000) / e(150000), 2)

# Chapitre 2 : échelle ordinale, deux codages croissants
A, B = [2, 2, 4], [1, 3, 3]
code2 = {1: 1, 2: 2, 3: 4, 4: 4.5, 5: 5}
ok("codage 1 : moyenne A", mean(A), 8 / 3)
ok("codage 1 : moyenne B", mean(B), 7 / 3)
ok("codage 2 : moyenne A", mean(code2[x] for x in A), 8.5 / 3)
ok("codage 2 : moyenne B", mean(code2[x] for x in B), 3)
assert mean(A) > mean(B) and mean(code2[x] for x in A) < mean(code2[x] for x in B), "le classement doit s'inverser"
ok("codage 1 : médiane A", median(A), 2)
ok("codage 1 : médiane B", median(B), 3)
ok("codage 2 : médiane A", median(code2[x] for x in A), 2)
ok("codage 2 : médiane B", median(code2[x] for x in B), 4)
# Exercice 2.2 : réponses 1,2,2,4,5 puis 5 recodé en 10
R = [1, 2, 2, 4, 5]
ok("Ex. 2.2 moyenne", mean(R), 2.8)
ok("Ex. 2.2 moyenne recodée", mean([1, 2, 2, 4, 10]), 3.8)
ok("Ex. 2.2 médiane", median(R), 2)
ok("Ex. 2.2 médiane recodée", median([1, 2, 2, 4, 10]), 2)

# Chapitre 3 : granularité et fréquence de sinistres
ok("Exemple 3.1 : 3 sinistres / 5 contrats-années", (0 + 1 + 0 + 2 + 0) / 5, 0.6)
expo = [1, 1, 0.5, 1, 0.25, 0.75]
sin = [0, 2, 1, 0, 0, 1]
ok("Exemple 3.2 exposition totale", sum(expo), 4.5)
ok("Exemple 3.2 nombre de sinistres", sum(sin), 4)
ok("Exemple 3.2 fréquence 4/4,5", sum(sin) / sum(expo), 0.888889, 1e-6)
ok("Exemple 3.2 erreur 4/6", sum(sin) / len(sin), 0.666667, 1e-6)
ok("Exemple 3.2 part de contrats sinistrés 3/6", sum(s > 0 for s in sin) / len(sin), 0.5)
# Exercice 3 (type examen) : 5 lignes de sinistres, 3 contrats distincts, 8 contrats, exposition 6,4
ok("Ex. 3.3 a) fréquence 5/6,4", 5 / 6.4, 0.78125)
ok("Ex. 3.3 b) part de contrats sinistrés 3/8", 3 / 8, 0.375)
ok("Ex. 3.3 c) piège 5/8", 5 / 8, 0.625)
# Exercice de synthèse : 12 sinistres, exposition 15 contrats-années
ok("Synthèse fréquence 12/15", 12 / 15, 0.8)
print("Tous les calculs sont vérifiés.")
