"""Recompute every number of the lesson "D'où viennent les données : sources, échantillons et biais de sélection"
(statistics path, video 2). Run: python verifier_calculs.py  (standard library only). Stops at the first mismatch.
Every figure is fictional: a made-up home insurance portfolio of Actu-Basics Assurance."""
from itertools import combinations


def ok(label, got, expected, tol=1e-9):
    assert abs(got - expected) <= tol, f"{label}: {got} instead of {expected}"
    print(f"OK  {label} = {got:.6g}")


# The portfolio (known only to John): 10 000 home policies
N_city, N_rural, eq_city, eq_rural = 6000, 4000, 3000, 1000
ok("Portfolio size", N_city + N_rural, 10000)
ok("True share equipped, %", (eq_city + eq_rural) / 10000 * 100, 40)
ok("City share equipped, %", eq_city / N_city * 100, 50)
ok("Rural share equipped, %", eq_rural / N_rural * 100, 25)

# Chapter 1: cost of each source, and the transaction file
ok("Census cost, EUR", 10000 * 5, 50000)
ok("Survey cost, EUR", 400 * 5, 2000)
ok("Survey cost as a share of the census, %", 2000 / 50000 * 100, 4)
ok("Detectors sold per customer", 12000 / 10000, 1.2)
ok("Sampling fraction 400 / 10 000 (video 1), %", 400 / 10000 * 100, 4)

# Chapter 2: the agency sample (convenience)
ok("Agency estimate, %", (90 * 0.5 + 10 * 0.25) / 100 * 100, 47.5)
ok("Agency bias, points", 47.5 - 40, 7.5)
ok("Agency with 1000 customers, same mix, %", (900 * 0.5 + 100 * 0.25) / 1000 * 100, 47.5)
# Proof with 4 customers: A, B equipped; C, D not
pop = {"A": 1, "B": 1, "C": 0, "D": 0}
pairs = list(combinations(pop, 2))
ok("Number of pairs", len(pairs), 6)
props = [sum(pop[u] for u in p) / 2 * 100 for p in pairs]
ok("Sum of the 6 proportions", sum(props), 300)
ok("Average of the 6 proportions, %", sum(props) / 6, 50)
ok("Pairs containing A", sum("A" in p for p in pairs), 3)
agency = list(combinations("ABC", 2))
aprops = [sum(pop[u] for u in p) / 2 * 100 for p in agency]
ok("Average of the 3 agency proportions, %", sum(aprops) / 3, 200 / 3, 1e-9)
ok("Agency bias in the toy example, points", sum(aprops) / 3 - 50, 50 / 3, 1e-9)
# Simple random samples of 400: three draws
draws = [158, 164, 161]
ok("Draw 1, %", draws[0] / 400 * 100, 39.5)
ok("Draw 2, %", draws[1] / 400 * 100, 41)
ok("Draw 3, %", draws[2] / 400 * 100, 40.25)
ok("Average of the three draws, %", sum(d / 400 * 100 for d in draws) / 3, 40.25)
# Volunteers on the website
ok("Volunteers estimate, %", 300 / 500 * 100, 60)
ok("Volunteers bias, points", 60 - 40, 20)

# Exercise 2.3 (exam type): commuting by bike
ok("True share of cyclists, %", 300 / 1000 * 100, 30)
ok("Bike shed + car park estimate, %", 120 / 200 * 100, 60)
ok("Bias, points", 60 - 30, 30)
ok("Same method with 400, %", 240 / 400 * 100, 60)
ok("Random sample of 100 with 28 cyclists, %", 28 / 100 * 100, 28)
ok("Gap of the random draw, points", 28 - 30, -2)

# Synthesis exam question
ok("Volunteers share among customers, %", 3000 / 50000 * 100, 6)

# Final board
for label, est, gap in [("agency", 47.5, 7.5), ("volunteers", 60, 20), ("random draw 1", 39.5, -0.5)]:
    ok(f"Gap of {label}, points", est - 40, gap)
print("All numbers checked.")
