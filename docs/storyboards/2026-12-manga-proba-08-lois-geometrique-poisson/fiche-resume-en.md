# Summary sheet · Probability path, video 8

**The geometric and Poisson distributions**

Prerequisites: video 7 (Bernoulli scheme, binomial distribution, variance), video 3 (complement), video 4 (conditional probability), video 2 (factorials). Actu-Basics Insurance is a fictional company.

## 1. Geometric distribution: the first success

- **Definition.** A Bernoulli trial with parameter p is repeated (identically, independently) until the first success. The trial X of the first success follows **G(p)**: **P(X = k) = (1 − p)^(k − 1) p**, k = 1, 2, 3, …
- **Example 1.1.** First six: P(X = 3) = (5/6)² × 1/6 = 25/216 ≈ 0.116.
- **Tail (proven).** **P(X > k) = (1 − p)^k** (k failures in a row); P(X ≤ k) = 1 − (1 − p)^k tends to 1. Example: P(X > 6) = (5/6)⁶ ≈ 0.335.
- **Theorem.** **E(X) = 1/p**, **V(X) = (1 − p)/p²**. First six: E = 6, V = 30, σ ≈ 5.48.
- **Memorylessness (proven).** **P(X > m + n | X > m) = P(X > n)**: failing does not bring success closer.
- **Other convention (Exam P).** Y = number of failures before the first success = X − 1: P(Y = k) = (1 − p)^k p, k = 0, 1, …; **E(Y) = (1 − p)/p**, V(Y) = V(X).

## 2. Poisson distribution: rare events

- **Definition.** λ > 0. X follows **P(λ)** if **P(X = k) = e^(−λ) λ^k / k!**, k = 0, 1, 2, … (e ≈ 2.718). λ = average number of events over the period.
- **Theorem.** **E(X) = V(X) = λ**.
- **Example 2.1.** λ = 2 claims a day: P(X = 0) = e^(−2) ≈ 0.135; P(X = 1) = P(X = 2) = 2e^(−2) ≈ 0.271; P(X ≤ 2) = 5e^(−2) ≈ 0.677; P(X ≥ 3) ≈ 0.323.
- **Origin.** B(n, p) with large n and small p is close to P(np): B(100, 0.02) gives P(X = 2) ≈ 0.273, versus 0.271 for P(2).
- **Method.** At rate λ per unit of time, over a period t: **P(λt)**. 2 a day means 14 a week.

## Common mistakes

- Mixing up "trial of the first success" (E = 1/p) and "number of failures before it" (E = (1 − p)/p).
- Keeping the λ from the question: 3 calls an hour, no call in 20 minutes: λ = 1, P = e^(−1) ≈ 0.368 (not e^(−3) ≈ 0.050).
- Forgetting a term in "at least": P(X ≥ 2) = 1 − P(X = 0) − P(X = 1).

## Exercises (answers)

1. **1.1** Penalties, p = 0.4: P(X = 3) = 0.144; P(X > 3) = 0.216; E(X) = 2.5.
2. **1.2 (exam style)** p = 0.1, N = claim-free years before the first claim: P(N = 2) = 0.081; P(N ≥ 3) = 0.729; E(N) = 9; V(N) = 90.
3. **2.1 (MCQ)** Poisson: number of claims reported in a month to a large agency (answer C).
4. **2.2** P(3): P(X = 0) ≈ 0.0498; P(X = 2) = 4.5e^(−3) ≈ 0.224; P(X ≥ 2) = 1 − 4e^(−3) ≈ 0.801.
5. **2.3 (exam style)** 6 calls an hour; 10 minutes: λ = 1; P(X = 2) = e^(−1)/2 ≈ 0.184; P(X ≥ 1) ≈ 0.632; over 1 h: σ = √6 ≈ 2.449.
6. **Review** P(0.2) per year: P(at least one) = 1 − e^(−0.2) ≈ 0.181; first year with a claim: G(0.181), E ≈ 5.52 years; no claim in 5 years: e^(−1) ≈ 0.368.
7. **Audience question** 0.5 claims a year, none in two years: e^(−1) ≈ 0.368.

**Key takeaway.** Waiting for the first success: geometric, E = 1/p, memoryless. Counting rare events: Poisson, E = V = λ, λ proportional to time.
