# Summary sheet · Actuarial path, video 23

**Cash-flow matching and immunization: Redington and full immunization** (Actuarial Lab session A1 s08)

Prerequisites: duration (video 21) and convexity (video 22). Fictional examples from Actu-Basics Insurance, a fictional company.

## 1. Exact cash-flow matching

- **Idea.** Buy securities whose cash flows exactly reproduce those of the liability: no interest rate risk.
- **Example.** Liability €1,000 at 1 year and €2,000 at 2 years; 2-year bond, 5% coupon, and 1-year zero-coupon: F = **€1,904.76**, coupon €95.24, Z = **€904.76**.

## 2. Redington immunization

- **Conditions.** At rate i0: (1) PV assets = PV liability; (2) equal durations; (3) asset convexity > liability convexity. The surplus S(i) then has a zero minimum at i0: it is positive for small changes.
- **Weights with two zero-coupons at times a < t < b:** P b = (t − a) ÷ (b − a) × L, P a = L − P b.
- **Example.** Liability €10,000 at 10 years, 5%: L = €6,139.13; 5- and 15-year zero-coupons at €3,069.57 each: X5 = **€3,917.63**, X15 = **€6,381.41**; C assets 122.45 > C liability 99.77. S(2%) = €86.32; S(8%) = €46.02.

## 3. Full immunization

- **Conditions.** One asset before and one after each liability, equal values and durations: the surplus is positive for **any** uniform change in rates.
- **Example.** Shock to 10%: assets 3,960.20, liability 3,855.43, S = **+€104.77**; to 1%: S = **+€171.24**.

## Common mistakes

- Buying equal nominal amounts (€6,322.72 of value instead of €6,139.13).
- Forgetting the convexity condition.
- Thinking immunization is permanent: rebalance as time passes and as the curve changes shape.

## Exercises (answers)

1. Matching: €1,442.31; €57.69; €442.31.
2. Liability at 6 years: L = €3,951.57; €1,975.79 each; X2 = **€2,137.01**, X10 = **€2,924.65**.
3. *Exam level.* L = €792.09; P6 = €475.26; P1 = €316.84; X1 = **€335.85**; X6 = **€674.16**.

**Key takeaway.** Same values, same durations, more convex assets: the surplus stays positive when rates move a little.
