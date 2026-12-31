# Summary sheet · Actuarial path, video 22

**Convexity and approximating the change in present value** (session A1 s07)

Prerequisites: duration (video 21), second derivative (Mathematics 6). Fictional examples from Actu-Basics Insurance, a fictional company.

## 1. Convexity

- **Definition.** C = P''(i) ÷ P = Σ t × (t + 1) × C<sub>t</sub> × v^(t+2) ÷ P.
- **Example 1.1.** €1,000 bond, 8% coupon, 3 years, at 6%: terms 134.34; 380.20; 9,684.47; sum 10,199.01; C = **9.6814**.
- Zero-coupon of maturity n: C = n × (n + 1) ÷ (1 + i)² (5 years at 4%: 27.7367). Perpetuity: C = 2 ÷ i².

## 2. Duration and convexity together

- **Proof (parabola).** ΔP ≈ −D<sub>mod</sub> × P × h + ½ × C × P × h²: the ½ comes from the second derivative of h².
- **Example 2.1.** At 7%: −27.72 + 0.51 = **−€27.21** (exact −€27.22).
- 3-point shock (animation): tangent −83.16; parabola −78.57; exact −78.77.
- Macaulay variant: P(i1) ≈ P(i0) × ((1 + i0) ÷ (1 + i1))^D = **€1,026.23**.

## 3. Comparing portfolios

- At equal duration, the more convex portfolio loses less when rates rise and gains more when they fall.
- **Example.** Bullet C = 27.21 against barbell C = 41.72.

## Common mistakes

- Using v^t instead of v^(t+2) (C = 10.878 instead of 9.6814).
- Forgetting the ½ (−€26.70 instead of −€27.21).
- Perpetuity: 2 ÷ i (40) instead of 2 ÷ i² (800).

## Exercises (answers)

€1.10,000 zero-coupon, 5 years, 4%, +1 point: −98.79 + 0.71 = **−€98.08**.
2. Perpetuity at 5%: C = **800**.
3. *Exam level.* Portfolio of video 21: C = **635.54**; convexity term +20.77; estimate **−€208.46** (exact −€210.30).

**Key takeaway.** ΔP ≈ −D<sub>mod</sub> × P × h + ½ × C × P × h²: duration gives the slope, convexity the curvature.
