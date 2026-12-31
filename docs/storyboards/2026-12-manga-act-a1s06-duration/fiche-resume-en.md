# Summary sheet · Actuarial path, video 21

**Macaulay duration and modified duration** (session A1 s06)

Prerequisites: bond price and yield curve (video 7), derivative (Mathematics 5). Fictional examples from Actu-Basics Insurance, a fictional company.

## 1. Macaulay duration, the average date of the cash flows

- **Definition.** D<sub>Mac</sub> = Σ t × PV(C<sub>t</sub>) ÷ P: each date weighted by the share of the price it represents.
- **Example 1.1.** €1,000, 8% coupon, 3 years, at 6%: PV = 75.47; 71.20; 906.79; P = **€1,053.46**; Σ t × PV = 2,938.24; D<sub>Mac</sub> = **2.7891 years** (weights 0.0716; 0.0676; 0.8608).
- Zero-coupon bond: D<sub>Mac</sub> = its maturity. Perpetuity: D<sub>Mac</sub> = (1 + i) ÷ i.

## 2. Modified duration, the price sensitivity

- **Proof.** P'(i) = −Σ t × C<sub>t</sub> × (1 + i)^(−t−1) = −D<sub>Mac</sub> × P ÷ (1 + i), hence D<sub>mod</sub> = −P'/P = D<sub>Mac</sub> ÷ (1 + i).
- **Approximation.** ΔP ≈ −D<sub>mod</sub> × P × Δi (Δi as a decimal).
- **Example 2.1.** D<sub>mod</sub> = 2.7891 ÷ 1.06 = **2.6312**; at 7%: ΔP ≈ −2.6312 × 1,053.46 × 0.01 = **−€27.72** (exact −€27.22).

## 3. Portfolios

- A portfolio's duration is the value-weighted average of the durations (not the simple average).
- **Example.** Bond (€1,053.46; 2.7891) + 10-year zero-coupon (€558.39; 10): D = **5.2872** (simple average 6.39: wrong).

## Common mistakes

- Weighting by nominal cash flows instead of present values (2.8065 instead of 2.7891).
- Using D<sub>Mac</sub> instead of D<sub>mod</sub> in the approximation (−€29.38 instead of −€27.72).
- Entering a one-point shock as 1 instead of 0.01.

## Exercises (answers)

1. 4-year annuity at 5%: (Ia) = 8.648760; a = 3.545951; D<sub>Mac</sub> = **2.4391**.
€2.10,000 zero-coupon at 5 years, 4%: P = €8,219.27; D<sub>mod</sub> = 4.8077; ΔP ≈ **−€98.79** (exact −€98.08).
3. *Exam level.* €2,000 perpetuity (D = 21) + €613.91 zero-coupon (D = 10): D = **18.4165**; D<sub>mod</sub> = 17.5395; ΔP ≈ **−€229.23** (exact −€210.30).

**Key takeaway.** D<sub>Mac</sub> is an average date; D<sub>mod</sub> = D<sub>Mac</sub> ÷ (1 + i) tells how much the price falls when the rate rises.
