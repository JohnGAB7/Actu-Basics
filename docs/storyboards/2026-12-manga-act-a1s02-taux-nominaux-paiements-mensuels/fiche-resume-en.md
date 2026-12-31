# Summary sheet · Actuarial path, video 4

**Nominal rates and monthly payments** (session A1 s02)

Prerequisites: factor v, discount rate, annuity-immediate and annuity-due, logarithm (video 3 "Compound interest and annuities certain"). All figures are fictional.

## 1. Nominal rate and effective rate

- **Definition.** i⁽ᵐ⁾ is the annual nominal rate convertible m times a year (an advertised rate); the rate applied to each m-th of a year is i⁽ᵐ⁾/m. Equivalent effective rate: 1 + i = (1 + i⁽ᵐ⁾/m)^m, and i⁽ᵐ⁾ = m [(1 + i)^(1/m) − 1].
- **Example 1.1.** 6% nominal: yearly 6%; quarterly 1.015⁴ − 1 = **6.1364%**; monthly 1.005¹² − 1 = **6.1678%**; continuous e^0.06 − 1 = **6.1837%**.
- **Example 1.2.** i = 4% effective: 1.04^(1/12) = 1.00327374; monthly rate 0.327374%; i⁽¹²⁾ = **3.9285%**.

## 2. Nominal discount rate and the continuous limit

- **Definition.** 1 + i = (1 − d⁽ᵐ⁾/m)^(−m). As m grows, i⁽ᵐ⁾ and d⁽ᵐ⁾ tend to δ = ln(1 + i), and d⁽ᵐ⁾ < δ < i⁽ᵐ⁾.
- **Example 2.1.** i = 4%: 1.04^(−1/12) = 0.99673694; d⁽¹²⁾ = 12 × 0.00326306 = **3.9157%**; δ = **3.9221%**; i⁽¹²⁾ = 3.9285%.

## 3. Annuities paid m times a year

| Annuity | Payments | Present value |
|---|---|---|
| immediate | 1/m at the end of each m-th of a year, n years | a⁽ᵐ⁾<sub>n</sub> = (1 − v^n) / i⁽ᵐ⁾ = (i / i⁽ᵐ⁾) a<sub>n</sub> |
| due | 1/m at the start of each m-th of a year | ä⁽ᵐ⁾<sub>n</sub> = (1 − v^n) / d⁽ᵐ⁾ |
| continuous | continuous flow of 1 a year | ā<sub>n</sub> = (1 − v^n) / δ |

- **Proof.** (1/m) Σ v^(k/m), k = 1 … mn: geometric sum = v^(1/m)(1 − v^n) / (1 − v^(1/m)); dividing by v^(1/m), the denominator becomes m [(1 + i)^(1/m) − 1] = i⁽ᵐ⁾.
- **Example 3.1.** Pension of €100 a month for 10 years at 4%: 1 − v¹⁰ = 0.324436; a⁽¹²⁾<sub>10</sub> = 8.25854; PV = 1,200 × 8.25854 = **€9,910.25** (yearly: €9,733.07).
- **Comparison (10 years, 4%).** yearly 8.11090 < monthly 8.25854 < continuous 8.27205.

## Common mistakes

- Dividing the effective rate by 12: 4% / 12 = 0.3333% gives 4.0742% a year; the right monthly rate is 1.04^(1/12) − 1 = 0.3274%.
- Taking a⁽¹²⁾ = 12 × a: the annuity a⁽ᵐ⁾ pays 1 in total per year; multiply by the yearly total (€1,200), not by the monthly payment.
- Comparing nominal rates of different frequencies without converting them to effective rates.

## Exercises (answers)

1. 5% nominal quarterly: 1.0125⁴ = 1.050945, i.e. **5.0945%** effective.
2. i = 3%: i⁽¹²⁾ = **2.9595%**, d⁽¹²⁾ = **2.9522%**, δ = **2.9559%**.
3. *Exam style.* Annuity of €2,400 a year, paid monthly, 15 years, at 3%: v¹⁵ = 0.641862; monthly **€29,042.89**; yearly **€28,651.04**; gap €391.85.

**Key takeaway.** An advertised rate is always converted to an effective rate before any comparison: 1 + i = (1 + i⁽ᵐ⁾/m)^m. An annuity paid monthly keeps its yearly total; only the calendar changes: a⁽ᵐ⁾<sub>n</sub> = (1 − v^n) / i⁽ᵐ⁾.
