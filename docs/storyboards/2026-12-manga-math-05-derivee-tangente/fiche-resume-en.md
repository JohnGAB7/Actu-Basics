# Derivatives: definition, tangent line and rules

Mathematics path, video 5 · Prerequisites: videos 1 (quadratics) and 4 (limits)

## 1. Derivative at a point and tangent line

**Definition.** f is differentiable at a if the rate of change (f(a + h) − f(a)) ÷ h has a finite limit when h tends to 0. This limit is the derivative f′(a). It is the slope of the tangent line, so the speed of change of f at a.

**Proof for x².** ((a + h)² − a²) ÷ h = (2ah + h²) ÷ h = 2a + h, which tends to 2a. So (x²)′ = 2x.

**Tangent line at a.** y = f(a) + f′(a) × (x − a): the value, plus the slope times the move.

Example: f(x) = x² at a = 3. f(3) = 9 and f′(3) = 6, so y = 9 + 6 × (x − 3) = 6x − 9.

**Watch out.** The absolute value is not differentiable at 0: the rate is 1 on the right and −1 on the left.

## 2. Rules

| Function | Derivative | Condition |
|---|---|---|
| constant k | 0 | |
| xⁿ | n × xⁿ⁻¹ | n integer, n ≥ 1 |
| eˣ | eˣ | |
| ln x | 1 ÷ x | x > 0 |
| u + v | u′ + v′ | |
| k × u | k × u′ | k constant |
| u × v | u′ × v + u × v′ | |
| u ÷ v | (u′ × v − u × v′) ÷ v² | v not zero |

**Idea of the product rule.** u × v is the area of a rectangle. When the sides grow by Δu and Δv, the area gains two strips, Δu × v and u × Δv, and a corner Δu × Δv, negligible after dividing by h.

## 3. Chain rule

(f ∘ g)′(x) = f′(g(x)) × g′(x): derivative of the outside, times derivative of the inside.

| Function | Derivative | Example |
|---|---|---|
| uⁿ | n × uⁿ⁻¹ × u′ | (2x + 1)⁵ gives 10 × (2x + 1)⁴ |
| exp(u) | exp(u) × u′ | exp(−x ÷ 2,000) gives −(1 ÷ 2,000) × exp(−x ÷ 2,000) |
| ln u (u > 0) | u′ ÷ u | ln(x² + 1) gives 2x ÷ (x² + 1) |

**Estimating a small change.** f(a + h) ≈ f(a) + f′(a) × h, if h is small.

## Common mistakes

- Swapping f(a) and f′(a) in the tangent equation: check by replacing x with a.
- Writing that the derivative of a product is the product of the derivatives: (x² × x³)′ = 5x⁴, not 6x³.
- Forgetting the derivative of the inside: the derivative of exp(−3x) is −3 × exp(−3x).

## Exercises and answers

1. Tangent to the curve of x² at a = −1? **y = −2x − 1.**
2. From the definition, f′(2) for f(x) = x² + 3x? **7.**
3. Limit of ((5 + h)² − 25) ÷ h when h tends to 0? **10, the derivative of x² at 5.**
4. f(x) = 4x³ − x² + 6: f′(1)? **f′(x) = 12x² − 2x, so 10.**
5. Derivative of (2x − 3) × eˣ? **(2x − 1) × eˣ.**
6. Where does the curve of 2x ÷ (x² + 1) have a horizontal tangent? **At (1, 1) and (−1, −1).**
7. Derivative of (5 − 2x)³? **−6 × (5 − 2x)².**
8. Slope at x = 2 of the curve of x × exp(−x ÷ 2)? **0.**
9. Exam style. €1,000 in 10 years is worth P(i) = 1,000 × (1 + i)⁻¹⁰. The rate goes from 5% to 5.1%: price drop? **P′(0.05) ≈ −5,846.79, so about €5.85 (exact drop: €5.82).**
