# Summary sheet · Probability path, video 7

**Variance of a random variable and the binomial distribution**

Prerequisites: video 6 (distribution, expected value, linearity), video 2 (combinations), video 4 (independence), video 5 (trees). Actu-Basics Insurance is a fictional company.

## 1. Variance and standard deviation

- **Definition.** μ = E(X). **V(X) = E[(X − μ)²] = Σ (xi − μ)² pi**; standard deviation **σ(X) = √V(X)**, in the unit of X.
- **Example 1.1.** Game A (0 or 2) and game B (−9 or 11), one chance in two: same mean 1, but V(A) = 1, V(B) = 100; σ = 1 and 10.
- **Shortcut formula (proven).** **V(X) = E(X²) − E(X)²**, with E(X²) = Σ xi² pi.
- **Example 1.2.** Three coins: E(X²) = 24/8 = 3; V(X) = 3 − 1.5² = 0.75; σ ≈ 0.866.
- **Affine transformation.** **V(aX + b) = a² × V(X)**, σ(aX + b) = |a| σ(X).

## 2. Binomial distribution

- **Bernoulli.** A trial with two outcomes: success (p), failure (1 − p). Bernoulli scheme: n identical and independent repetitions. The number X of successes follows **B(n, p)**.
- **Theorem.** **P(X = k) = C(n, k) p^k × (1 − p)^(n − k)** for k = 0, …, n (number of paths × probability of one path); **E(X) = np**, **V(X) = np(1 − p)**.
- **Example 2.1.** Three penalty kicks, p = 0.7: P(X = 2) = 3 × 0.7² × 0.3 = 0.441.
- **Example 2.2.** Full distribution: 0.027; 0.189; 0.441; 0.343; E(X) = 2.1 = 3 × 0.7.

## Common mistakes

- Writing V(aX + b) = aV(X) + b: variance is not linear; V(−2X + 5) = 4V(X).
- Forgetting the binomial coefficient: 0.7² × 0.3 = 0.147 is a single path; P(X = 2) = 0.441.
- Using the binomial distribution without independence (draws without replacement) or without a fixed number of trials.

## Exercises (answers)

1. **1.1** Die: E(X²) = 91/6; V(X) = 35/12 ≈ 2.917; σ ≈ 1.708.
2. **1.2 (exam style)** N: 0 (0.7), 1 (0.2), 2 (0.1): V(N) = 0.6 − 0.16 = 0.44; C = 500N + 100: V(C) = 110,000, σ(C) ≈ 331.7.
3. **2.1 (MCQ)** Binomial: the number of sixes in 10 rolls (answer B).
4. **2.2 (exam style)** B(5, 0.1): P(X = 0) = 0.59049; P(X = 1) = 0.32805; P(X ≥ 2) = 0.08146; E = 0.5; V = 0.45.
5. **Review** 10-question quiz with 4 choices, guessing: X ~ B(10, 0.25); P(X = 5) = 252 × 0.25⁵ × 0.75⁵ ≈ 0.058; E(X) = 2.5; σ ≈ 1.37.
6. **Audience question** 20 questions: E = 5; σ = √3.75 ≈ 1.94.

**Key takeaway.** V(X) = E(X²) − E(X)²; V(aX + b) = a² × V(X); binomial: number of paths × probability of one path, E = np, V = np(1 − p).
