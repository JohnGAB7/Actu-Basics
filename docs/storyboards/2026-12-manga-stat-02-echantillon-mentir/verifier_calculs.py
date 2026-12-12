"""Recompute every number of the lesson "Pourquoi un échantillon peut mentir" (statistics path, video 2).
Run: python verifier_calculs.py  (standard library only). Stops at the first mismatch."""
import random
from math import comb


def ok(label, got, expected, tol=1e-9):
    assert abs(got - expected) <= tol, f"{label}: {got} instead of {expected}"
    print(f"OK  {label} = {got:.6g}")


# Opening and chapter 2: the 1936 poll (Lusinchi 2012)
ok("Return rate 2.4 M / 10 M, %", 2.4 / 10 * 100, 24)
ok("Gap between forecast and result for the winner, points", 61 - 41, 20)

# Chapter 2: laboratory, commuting times of the 20 employees (fictional)
everyone = [4, 7, 9, 11, 12, 14, 15, 16, 18, 19, 21, 23, 25, 26, 27, 29, 32, 35, 38, 44]
volunteers = [9, 16, 25, 26, 27, 29, 32, 35, 38, 44]
ok("Mean of the 20", sum(everyone) / 20, 21.25)
ok("Share under 20 min, the 20, %", sum(t < 20 for t in everyone) / 20 * 100, 50)
ok("Mean of the 10 volunteers", sum(volunteers) / 10, 28.1)
ok("Share under 20 min, volunteers, %", sum(t < 20 for t in volunteers) / 10 * 100, 20)
ok("Bias on the mean, minutes", 28.1 - 21.25, 6.85)
ok("Bias on the share, points", 20 - 50, -30)
# Proof that size does not fix it: the same company copied 100 times
ok("Company x100, respondents", 10 * 100, 1000)
ok("Company x100, respondents under 20 min, %", 2 * 100 / (10 * 100) * 100, 20)

# Chapter 2: inclusion probability and design weight
ok("Simple random sample 200 of 5000, pi", 200 / 5000, 0.04)
ok("Design weight 1/pi", 1 / (200 / 5000), 25)
# Worked example: stratified sample with oversampling (fictional insurer)
N1, N2, n1, n2 = 800, 200, 50, 50
ok("Stratum 1 pi = 50/800", n1 / N1, 0.0625)
ok("Stratum 1 weight", N1 / n1, 16)
ok("Stratum 2 pi = 50/200", n2 / N2, 0.25)
ok("Stratum 2 weight", N2 / n2, 4)
ok("Proportional allocation, stratum 1 for n = 100", 100 * N1 / (N1 + N2), 80)
y1, y2 = 1000, 4000
ok("Raw sample mean, EUR", (n1 * y1 + n2 * y2) / (n1 + n2), 2500)
ok("Weighted numerator", 16 * 50 * 1000 + 4 * 50 * 4000, 1_600_000)
ok("Sum of weights = N", 16 * 50 + 4 * 50, 1000)
ok("Weighted mean, EUR", (16 * 50 * 1000 + 4 * 50 * 4000) / 1000, 1600)
ok("Same as 0.8 x 1000 + 0.2 x 4000", 0.8 * 1000 + 0.2 * 4000, 1600)
ok("Overestimate of the raw mean, %", (2500 - 1600) / 1600 * 100, 56.25)
# Exercise 2.2: weight of a simple random sample
ok("Ex 2.2 pi = 60/1200", 60 / 1200, 0.05)
ok("Ex 2.2 weight", 1200 / 60, 20)
# Exercise 2.3 (exam type): two strata, 30 drawn in each
ok("Ex 2.3 weight stratum 1", 900 / 30, 30)
ok("Ex 2.3 weight stratum 2", 300 / 30, 10)
ok("Ex 2.3 raw share with a claim, %", (6 + 15) / 60 * 100, 35)
ok("Ex 2.3 weighted share, %", (30 * 6 + 10 * 15) / (30 * 30 + 10 * 30) * 100, 27.5)
ok("Ex 2.3 same via population shares, %", (0.75 * 0.2 + 0.25 * 0.5) * 100, 27.5)

# Chapter 3: chance allocation of 20 volunteers including 7 smokers, two groups of 10
total = comb(20, 10)
p43 = 2 * comb(7, 4) * comb(13, 6) / total
p61 = (comb(7, 0) * comb(13, 10) + comb(7, 1) * comb(13, 9)
       + comb(7, 6) * comb(13, 4) + comb(7, 7) * comb(13, 3)) / total
ok("Split 4-3 or 3-4, %", round(p43 * 100), 65)
ok("Split 6-1 or worse, %", round(p61 * 100, 1), 5.7)
ok("About one draw in 17", round(1 / p61), 17)
random.seed(2026)
draws = 10_000
bad = 0
for _ in range(draws):
    people = [1] * 7 + [0] * 13
    random.shuffle(people)
    s = sum(people[:10])
    bad += s >= 6 or s <= 1
ok("Simulation of 10 000 draws, 6-1 or worse, % (tolerance 0.6)", bad / draws * 100, 5.7, 0.6)

# Chapter 4: bicycle theft complaints (fictional town)
ok("Complaints 2022-2023, %", round((620 - 410) / 410 * 100), 51)
# Non-response on incomes (fictional survey)
ok("Mean of the 100 households, EUR", (80 * 2500 + 20 * 5000) / 100, 3000)
ok("Underestimate, EUR", 3000 - 2500, 500)
ok("Underestimate, % (rounded)", round((3000 - 2500) / 3000 * 100, 1), 16.7)
# Unit error in the claims file
ok("Mean with the entry error", (2500 * 3 + 2.5) / 4, 1875.625)
ok("Drop, % (about a quarter)", round((2500 - 1875.625) / 2500 * 100), 25)
# Exercise 4.3 (exam type): duplicate and unit error
raw = [1200, 1500, 900, 1500, 1.8, 2100]
ok("Displayed sum", sum(raw), 7201.8)
ok("Displayed mean", sum(raw) / 6, 1200.3)
clean = [1200, 1500, 900, 1800, 2100]
ok("Corrected sum", sum(clean), 7500)
ok("Corrected mean", sum(clean) / 5, 1500)
# Exercise 4.2: unemployment rate
ok("Jump 7.1 to 8.4, points", 8.4 - 7.1, 1.3, 1e-9)

# Chapter 5: measure = true value + bias + noise
ok("Scale reading", 70 + 2 + 0, 72)
readings = [70 + 2 + e for e in (1, -2, 0.5, 0.5)]
ok("Four readings, 1st", readings[0], 73)
ok("Four readings, 2nd", readings[1], 70)
ok("Mean of four readings", sum(readings) / 4, 72)
ok("Mean of the noise", (1 - 2 + 0.5 + 0.5) / 4, 0)

# Synthesis exam question: e-mail survey
ok("Response rate 6000 / 40000, %", 6000 / 40000 * 100, 15)
# Closing question: online poll
ok("Audience question: 2 M answers", 2_000_000, 2e6)
print("All numbers checked.")
