# Summary sheet · Probability path, video 22

**The gamma and beta distributions**

Prerequisites: videos 6 and 7 (mean, linearity, the shortcut formula for the variance), 9 (density, exponential distribution, antiderivatives), 10 (uniform distribution), 14 (distribution function, F' = f) and 15 (moment generating functions, uniqueness, sums). Actu-Basics Insurance is a fictitious company.

## 1. The gamma function

**Definition.** For α > 0: Γ(α) = ∫₀^∞ x^(α − 1) × e^(−x) dx. Γ(1) = 1 (area under the exponential density with parameter 1).

**Tool: integration by parts.** From (u × v)' = u' × v + u × v', integrate from a to b:
∫ u × v' dx = [u × v] − ∫ u' × v dx.

**Proven property.** With u = x^α and v' = e^(−x): Γ(α + 1) = α × Γ(α) (the bracket is zero: at 0, x^α = 0; at infinity, the exponential wins).

Consequences: Γ(n) = (n − 1)! for every whole number n ≥ 1; Γ(1/2) = √π (admitted); Γ(5/2) = 3/2 × 1/2 × √π ≈ 1.329.

## 2. The gamma distribution (shape α, scale θ)

f(x) = x^(α − 1) × e^(−x/θ) / (Γ(α) × θ^α), for x > 0.

- α = 1: exponential distribution with mean θ (video 9, λ = 1/θ).
- Total area 1: set x = θ × u (dx = θ × du), ∫ x^(α − 1) e^(−x/θ) dx = θ^α × Γ(α).
- E(X) = α × θ; E(X²) = α × (α + 1) × θ²; V(X) = α × θ² (shortcut formula).
- Sum of n independent exponentials with mean θ: M(t) = (1 − θt)^(−n), the generating function of the gamma (n, θ) distribution. By uniqueness (video 15), it is the time until the n-th event.
- Survival for a whole number α (proven by differentiation, with F' = f): P(X > x) = e^(−u) × (1 + u + u²/2! + … + u^(α − 1)/(α − 1)!), with u = x/θ.

**Example.** Claims separated by exponential waits with mean 2 days; T = time until the 3rd claim, gamma (3, 2). P(T > 4) = e^(−2) × (1 + 2 + 2) = 5e^(−2) ≈ 0.6767, so P(T ≤ 4) ≈ 0.3233. E(T) = 6; V(T) = 12; σ ≈ 3.46.

## 3. The beta distribution (parameters a and b)

f(x) = Γ(a + b) / (Γ(a) × Γ(b)) × x^(a − 1) × (1 − x)^(b − 1), for 0 ≤ x ≤ 1.

- a = b = 1: uniform distribution on [0, 1] (video 10).
- Beta integral (admitted): ∫₀¹ x^(a − 1) (1 − x)^(b − 1) dx = Γ(a) × Γ(b) / Γ(a + b). Check for a = 2, b = 3: 1/2 − 2/3 + 1/4 = 1/12 = 1 × 2/24.
- E(X) = a/(a + b); E(X²) = a(a + 1)/((a + b)(a + b + 1)); V(X) = ab/((a + b)²(a + b + 1)).
- Reading the parameters: the power of x is a − 1, the power of (1 − x) is b − 1.

**Example.** f(x) = 12x(1 − x)²: beta (2, 3), constant 24/2 = 12. P(X > 0.5) = 12 × (1/12 − 11/192) = 5/16 = 0.3125. E(X) = 0.4; V(X) = 0.04; σ = 0.2.

## Common mistakes

- Gamma distribution: θ is a scale, not a rate. E(X) = α × θ, not α/θ. With the rate λ = 1/θ: E = α/λ, V = α/λ².
- Beta distribution: E(X) = a/(a + b), not a/b. Do not read a and b straight from the powers (add 1).

## Exercises (answers)

| No. | Question | Answers |
|---:|---|---|
| 1.1 | Γ(5); Γ(7/2) | 24; 15/8 × √π ≈ 3.323 |
| 1.2 | Claim with gamma (2, 500): E, σ, P(X > 1,000) | 1,000; ≈ 707.1; 3e^(−2) ≈ 0.4060 |
| 2.1 | f(x) = 30x(1 − x)⁴ | beta (2, 5), constant 720/24 = 30 |
| 2.2 | f(x) = 6x(1 − x): parameters, P(X < 0.25), E, V | (2, 2); 0.15625; 0.5; 0.05 |
| Audience question | Claim with gamma (4, 250): E and σ? | E = 1,000; σ = √(4 × 250²) = 500 |

*Actu-Basics · Enlightening through numbers.*
