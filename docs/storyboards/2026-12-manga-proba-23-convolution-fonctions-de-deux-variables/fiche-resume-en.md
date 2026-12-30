# Summary sheet · Probability path, video 23

**Sum of two continuous variables: convolution**

Prerequisites: videos 9 (density, antiderivatives), 14 (distribution function, F' = f, chain rule), 16 (joint density, double integral, independence) and 22 (gamma distribution). Actu-Basics Insurance is a fictitious company.

## 1. Convolution

**Theorem.** If X and Y are independent, with densities f_X and f_Y, then S = X + Y has density:

f_S(s) = ∫ f_X(x) × f_Y(s − x) dx.

Intuition: for the sum to equal s, X equals x and Y equals exactly s − x; we multiply (independence) and add over all the ways of splitting s.

**Proof.** Joint density = f_X(x) × f_Y(y) (video 16). F_S(s) = P(X + Y ≤ s) = ∫ f_X(x) × F_Y(s − x) dx. Differentiate in s: the derivative of F_Y(s − x) is f_Y(s − x) × 1 (video 14, chain rule). So f_S = F_S' = ∫ f_X(x) × f_Y(s − x) dx.

**Bounds.** The product is non-zero only if x is in the support of X AND s − x is in that of Y.

**Examples.**

| X and Y | Bounds | Density of S |
|---|---|---|
| Uniform on [0, 1] | max(0, s − 1) ≤ x ≤ min(1, s) | s on [0, 1], 2 − s on [1, 2] (triangle) |
| Exponential with mean 1 | 0 ≤ x ≤ s | s × e^(−s) (gamma with shape 2) |
| Exponential with means 1 and 2 | 0 ≤ x ≤ s | e^(−s/2) − e^(−s) |

P(X + Y ≤ 1.5) for two uniforms: 1 − 0.5²/2 = 0.875. For means 1 and 2: P(S > 2) = 2e^(−1) − e^(−2) ≈ 0.6004.

## 2. Beyond sums: the distribution function method

For Z = g(X, Y) with joint density f:

1. for each z, draw the region {g(x, y) ≤ z};
2. F_Z(z) = double integral of f over this region;
3. f_Z = F_Z'.

**Example.** X, Y independent uniform on [0, 1], W = Y/X:
- 0 < w ≤ 1: F_W(w) = P(Y ≤ w × X) = w/2 (triangle);
- w > 1: F_W(w) = 1 − 1/(2w) (complement);
- f_W(w) = 1/2 on (0, 1], 1/(2w²) beyond; P(W ≤ 2) = 0.75.

## Common mistakes

- Adding the densities: the total area would be 2.
- Integrating from 0 to infinity without the support of Y: the bounds come from both supports.
- Keeping one formula for every value of z: the region can change shape (here at w = 1).

## Exercises (answers)

| No. | Question | Answers |
|---:|---|---|
| 1.1 | X, Y exponential with mean 1: P(S < 2), E(S) | 1 − 3e^(−2) ≈ 0.5940; 2 |
| 1.2 | Means 1 and 2: density of S, P(S > 2) | e^(−s/2) − e^(−s); ≈ 0.6004 |
| 2.1 | Uniforms: P(X + Y < 0.5) | 0.125 |
| 2.2 | Exponential with mean 1, W = Y/X | F_W(w) = w/(1 + w); P(Y ≤ 2X) = 2/3; median 1 |
| Audience question | Uniforms: P(X + Y < 1.2) | 1 − 0.8²/2 = 0.68 |

*Actu-Basics · Enlightening through numbers.*
