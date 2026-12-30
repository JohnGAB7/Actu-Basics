# Summary sheet · Probability path, video 10

**Normal, uniform, lognormal and Pareto distributions**

Prerequisites: video 9 (density, probability = area, mean and variance as integrals), videos 6 and 7 (E(aX + b), V(aX + b)), natural logarithm and exponential. Actu-Basics Insurance is a fictional company.

## 1. Uniform distribution

- **Definition.** a < b: X ~ **U([a, b])** has density **f(x) = 1/(b − a)** on [a, b] (0 elsewhere). **P(c ≤ X ≤ d) = (d − c)/(b − a)**: favourable length / total length.
- **Example 1.1.** A bus every 15 min, wait U([0, 15]): P(X > 10) = 5/15 = 1/3 ≈ 0.333; E(X) = 7.5 min.
- **Proof.** **E(X) = (a + b)/2**, E(X²) = (a² + ab + b²)/3, **V(X) = (b − a)²/12**; for [0, 15], V = 225/12 = 18.75.

## 2. Normal distribution

- **Definition.** X ~ **N(μ, σ²)**: bell-shaped density f(x) = e^(−(x − μ)²/(2σ²)) / (σ√(2π)), symmetric about μ; **E(X) = μ**, **V(X) = σ²** (accepted). The second parameter is the **variance**.
- **Standardizing.** **Z = (X − μ)/σ ~ N(0, 1)**; **P(X ≤ x) = Φ((x − μ)/σ)**; **Φ(−z) = 1 − Φ(z)**.
- **Example 2.2.** Heights N(170, 10²): P(X ≤ 185) = Φ(1.5) = 0.9332; P(X > 185) = 0.0668; P(160 ≤ X ≤ 180) = 2Φ(1) − 1 = 0.6826.
- **68-95-99.7 rule.** P(|Z| ≤ 1) ≈ 0.683; P(|Z| ≤ 2) ≈ 0.954; P(|Z| ≤ 3) ≈ 0.997. Know by heart: Φ(1.645) = 0.95; Φ(1.96) = 0.975.
- **Percentile.** Height exceeded by 5% of students: q = 170 + 1.645 × 10 = 186.45 cm.

## 3. Lognormal and Pareto (large amounts)

- **Lognormal.** X > 0 with **ln X ~ N(μ, σ²)**: **P(X ≤ x) = Φ((ln x − μ)/σ)**; **median = e^μ**; **E(X) = e^(μ + σ²/2)** (accepted, proven in video 15).
- **Example 3.2.** ln X ~ N(7, 1): ln 2,000 ≈ 7.60; P(X > 2,000) = 1 − Φ(0.60) = 1 − 0.7257 = 0.2743; E(X) = e^7.5 ≈ 1,808; median e^7 ≈ 1,097.
- **Pareto (Exam P form).** α, θ > 0: **f(x) = α θ^α / (x + θ)^(α+1)** for x ≥ 0; **P(X > x) = (θ/(x + θ))^α** (proven); **E(X) = θ/(α − 1)** if α > 1 (infinite otherwise).
- **Example 3.3.** α = 3, θ = 2,000: P(X > 3,000) = (2/5)³ = 0.064; E(X) = 1,000.

## Common mistakes

- Dividing by the variance: N(170, 100) is standardized with σ = √100 = 10, not 100.
- Forgetting symmetry: for a value below the mean, Φ(−z) = 1 − Φ(z).
- Taking e^μ as the mean of a lognormal: it is the median; E(X) = e^(μ + σ²/2).

## Exercises (answers)

1. **1.1** U([2, 6]): P(X > 5) = 1/4; P(X = 4) = 0; E(X) = 4; V(X) = 16/12 = 4/3 ≈ 1.333.
2. **2.1 (multiple choice)** N(50, 16): σ = 4; P(X < 46) = Φ(−1) = 1 − 0.8413 = 0.1587 (answer B).
3. **2.2 (exam style)** N(1,000, 200²): P(X > 1,300) = 0.0668; P(800 to 1,200) = 0.6826; amount exceeded with probability 2.5%: 1,000 + 1.96 × 200 = 1,392.
4. **3.1 (exam style)** Pareto α = 2, θ = 500: P(X > 500) = 0.25; E(X) = 500; median 500√2 − 500 ≈ 207.
5. **Review** ln X ~ N(7, 1): P(X > 2,000) ≈ 0.2743; E(X) ≈ 1,808; median ≈ 1,097.
6. **Question for viewers** Pareto α = 3, θ = 2,000: median amount 2,000 (2^(1/3) − 1) ≈ 520.

**Key takeaway.** Normal distribution: standardize with the standard deviation, then read the table. Large claims have heavy tails (lognormal, Pareto).
