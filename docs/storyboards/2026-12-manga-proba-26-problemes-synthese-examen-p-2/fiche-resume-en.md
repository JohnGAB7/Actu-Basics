# Summary sheet · Probability path, video 26

**Exam P style mixed problems (2)**

Prerequisites: the method of video 20 and videos 21 to 25. Nothing new is taught. Actu-Basics Insurance is a fictional company.

## The method (video 20)

1. Name the variables and recognise their distributions.
2. Write in symbols what is asked.
3. Choose the tool and compute, without skipping a step.
4. Check the order of magnitude, then compare with the choices.

## The seven problems

| No. | Topic (video) | Tool | Answer |
|---:|---|---|---|
| 1 | 3rd accepted file is the 5th examined, p = 0.4 (21) | negative binomial: C(4, 2) × 0.4³ × 0.6² | ≈ 0.138 |
| 2 | 1 fraud among 4 drawn without replacement, batch of 20 with 5 frauds (21) | hypergeometric: C(5, 1) × C(15, 3) / C(20, 4) | ≈ 0.470 |
| 3 | Gamma with shape 2, scale 3: P(X > 6) (22) | survival for integer shape: e^(−x/θ) × (1 + x/θ) | 3e^(−2) ≈ 0.406 |
| 4 | Rate h(t) = 0.04 × t: P(T > 5) (25) | S = e^(−H), H(5) = 0.04 × 25/2 = 0.5 | e^(−0.5) ≈ 0.6065 |
| 5 | Density 12x²(1 − x): P(X > 0.5) (22) | beta(3, 2), antiderivative 4x³ − 3x⁴ | 0.6875 |
| 6 | X, Y independent uniforms: P(X + Y > 1.5) (23) | triangular density, f_S(s) = 2 − s on [1, 2] | 0.125 |
| 7 | Bivariate normal, means 10 and 20, σ 2 and 5, ρ = 0.4: P(Y > 25 \| X = 13) (24) | mean 23, σ = 5 × √0.84 ≈ 4.58 | 1 − Φ(0.44) ≈ 0.33 |

## Review (opening question)

Two independent repairs, exponential with mean 2 hours: S ~ gamma(2, 2) (video 22, confirmed by the convolution of video 23). E(S) = 4, V(S) = 8, P(S > 6) = e^(−3) × (1 + 3) = 4e^(−3) ≈ 0.199.

## Traps taken apart

- Negative binomial: the last trial is forced; C(5, 3) × 0.4³ × 0.6² = 0.2304 is wrong.
- Without replacement: not the binomial (4 × 0.25 × 0.75³ ≈ 0.42 is wrong).
- Hazard rate: it is not a probability; 1 − h(5) = 0.8 is wrong.
- Beta distribution: the mean 0.6 is not the probability asked.
- Bivariate normal: given X, the variance is multiplied by (1 − ρ²).

*Actu-Basics · Enlightening through numbers.*
