# Summary sheet · Actuarial path, video 7

**Bonds and the yield curve** (session A1 s05)

Prerequisites: factor v and annuity-immediate a<sub>n</sub> (video 3 "Compound interest and annuities certain"). Fictional bonds and curve.

## 1. The price of a bond

- **Definition.** Face value F, coupon c = F q at the end of each year for n years, then F. At the yield to maturity y: P = Σ c/(1 + y)^t + F/(1 + y)^n = c a<sub>n</sub> + F v^n (annuity and v computed at rate y).
- **Example 1.1.** €1,000, 5% coupon, 5 years, y = 4%: a<sub>5</sub> = 4.451822, v⁵ = 0.821927; P = 222.59 + 821.93 = **€1,044.52**.

## 2. Premium, par and discount

- **Definition.** P − F = (c − F y) a<sub>n</sub>: premium if q > y, par if q = y, discount if q < y. With fixed cash flows, the price falls when y rises (decreasing, convex curve).
- **Example 2.1.** Same bond: **€1,044.52** at 4% (premium), **€1,000** at 5% (par), **€957.88** at 6% (discount).
- **Example 2.2.** Premium at 4%: (50 − 40) × 4.451822 = **€44.52**.

## 3. Spot rate curve and forward rates

- **Definitions.** The spot rate s<sub>t</sub> discounts a single payment made in t years: P = Σ C<sub>t</sub> / (1 + s<sub>t</sub>)^t. Forward rate: 1 + f<sub>t−1,t</sub> = (1 + s<sub>t</sub>)^t / (1 + s<sub>t−1</sub>)^(t−1). These are implied rates, not forecasts.
- **Example 3.1.** €1,000, 5% coupon, 3 years; s<sub>1</sub> = 3%, s<sub>2</sub> = 3.5%, s<sub>3</sub> = 4%: 48.54 + 46.68 + 933.45 = **€1,028.67**; single yield ≈ 3.9677%.
- **Example 3.2.** f<sub>1,2</sub> = 1.071225 / 1.03 − 1 = **4.0024%**; f<sub>2,3</sub> = 1.124864 / 1.071225 − 1 = **5.0073%**.

## 4. Duration and convexity

- **Definitions.** D<sub>Mac</sub> = Σ t PV(C<sub>t</sub>) / P; D<sub>mod</sub> = D<sub>Mac</sub> / (1 + y); ΔP/P ≈ −D<sub>mod</sub> Δy + ½ C (Δy)², shock as a decimal.

| t | Cash flow | PV at 4% | t × PV |
|---|---|---|---|
| 1 | €50 | €48.08 | 48.08 |
| 2 | €50 | €46.23 | 92.46 |
| 3 | €50 | €44.45 | 133.35 |
| 4 | €50 | €42.74 | 170.96 |
| 5 | €1,050 | €863.02 | 4,315.12 |
| Total | | €1,044.52 | 4,759.96 |

- **Example 4.2.** D<sub>Mac</sub> = **4.5571** years; D<sub>mod</sub> = **4.3818**; C = **24.4766**. Shock of +1 point: −4.3818% + 0.1224% ≈ **−4.26%** (exact: €1,000 at 5%, i.e. −4.26%).

## Common mistakes

- Adding up the cash flows without discounting (€1,250).
- Taking the average of spot rates for the forward rate (3.25% instead of 4.00%).
- Entering a one-point shock as 1 instead of 0.01 (−438%!).
- Believing the yield to maturity is a guaranteed return: default, liquidity and coupon reinvestment matter.

## Exercises (answers)

1. Same bond at 6%: 210.62 + 747.26 = **€957.88**.
€2.1,000, 4% coupon, 4 years, y = 5%: discount; 141.84 + 822.70 = **€964.54**.
3. s<sub>1</sub> = 2%, s<sub>2</sub> = 3%: f<sub>1,2</sub> = 1.0609 / 1.02 − 1 = **4.01%**.
4. *Exam style.* €1,000, 5% coupon, 5 years, y = 4%: (a) **€1,044.52**; (b) +0.5 point: −2.1909% + 0.0306% ≈ **−2.16%** (exact −2.1606%).

**Key takeaway.** P = c a<sub>n</sub> + F v^n; when rates rise, the price falls, and duration tells by how much.
