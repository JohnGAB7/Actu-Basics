# Summary sheet · Actuarial path, video 3

**Compound interest and annuities certain** (session A1 s01)

Prerequisites: powers, fractions, compound interest (video 2 "Simple and compound interest"). Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. Accumulating and discounting

- **Definition.** At annual effective rate i, a capital C is worth C (1 + i)^t at time t: this is **accumulation**. **Discounting** is the reverse, with the factor v = 1 / (1 + i): PV = F v^t.
- **Method.** Sums at different dates can only be added at the same date: draw the timeline, discount each cash flow with its own exponent, then add. Check: at a zero rate, you get the sum of the flows.
- **Example 1.1.** €10,000 in 5 years at 4%: v = 0.961538; v^5 = 0.821927; PV = **€8,219.27** (and 8,219.27 × 1.04^5 = €10,000).
- **Example 1.2.** €1,000 in 5 years and €500 in 10 years at 2.5%: 883.85 + 390.60 = **€1,274.45** (not €1,500).

## 2. Discount rate and force of interest

- **Definitions.** d = i / (1 + i) = i v = 1 − v (interest paid in advance); δ = ln(1 + i), and (1 + i)^t = e^(δ t). For i > 0: d < δ < i.
- **Example 2.1.** i = 2.5%: v = 0.975610; d = 2.4390%; δ = 2.4693%.
- **Example 2.2.** A €1,000 loan discounted at 6%: €60 withheld, €940 received; i = d / (1 − d) = 60 / 940 = **6.38%**.

## 3. Annuity-immediate and annuity-due

| Annuity | Times of the €1 payments | Present value |
|---|---|---|
| immediate | 1, 2, …, n (end of period) | a<sub>n</sub> = (1 − v^n) / i |
| due | 0, 1, …, n − 1 (start of period) | ä<sub>n</sub> = (1 − v^n) / d = (1 + i) a<sub>n</sub> |

- **Proof.** S = v + … + v^n; S − vS = v − v^(n+1); since 1 − v = i v, S = (1 − v^n) / i. At a zero rate, a<sub>n</sub> = n.
- **Example 3.1.** 3 × €1,000 at year end at 2.5%: 975.61 + 951.81 + 928.60 = **€2,856.02** = 1,000 × 2.856024.
- **Example 3.2.** Same payments at the start of the year: 1,000 + 975.61 + 951.81 = **€2,927.42** = 1.025 × 2,856.02.

## 4. Accumulated value of an annuity

- **Definition.** s<sub>n</sub> = ((1 + i)^n − 1) / i = (1 + i)^n a<sub>n</sub>: value at time n of the n payments.
- **Example 4.1 (common thread).** Marvette pays €1,200 at the end of each year for 35 years at 3%: 1.03^35 = 2.813862; s<sub>35</sub> = 60.462082; **€72,554.50** for €42,000 paid in (€30,554.50 of interest).
- **Sensitivity.** A higher rate lowers present values; distant payments react the most. Model: fixed rate, certain flows, no risk.

## Common mistakes

- Adding euros from different dates (1,000 + 500 = €1,500) or discounting every flow with the same exponent.
- Confusing discount rate and interest rate: a 6% discount costs 6.38% interest.
- Using the annuity-immediate for payments at the start of the period: write the dates on a timeline first.

## Exercises (answers)

1. PV of €500 in 2 years at 4%: 500 / 1.0816 = **€462.28**.
2. Rent of €900 at the start of each year for 5 years at 3%: a<sub>5</sub> = 4.579707; ä<sub>5</sub> = 4.717098; **€4,245.39**.
3. *Exam style.* Paid €2,000 (t = 1) and €1,500 (t = 4), received €300 (t = 2), at 5%: (a) 1,904.76 + 1,234.05 − 272.11 = **€2,866.71**; (b) zero rate: **€3,200**; (c) d = **4.76%**, δ = **4.88%**.

**Key takeaway.** Before any formula, draw the timeline: each payment has its date, and you only add at the same date. a<sub>n</sub> = (1 − v^n) / i, ä<sub>n</sub> = (1 + i) a<sub>n</sub>, s<sub>n</sub> = ((1 + i)^n − 1) / i.
