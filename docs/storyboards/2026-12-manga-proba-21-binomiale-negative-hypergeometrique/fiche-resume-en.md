# Summary sheet · Probability path, video 21

**The negative binomial and hypergeometric distributions**

Prerequisites: videos 2 (counting), 4 (independence), 7 (variance, the shortcut formula, the binomial distribution), 8 (the geometric distribution, memorylessness) and 13 (total expectation). Actu-Basics Insurance is a fictitious company.

## 1. The negative binomial distribution: the trial of the r-th success

**Definition.** A Bernoulli trial with parameter p is repeated, identically and independently. X = trial of the r-th success (values r, r + 1, r + 2…).

P(X = k) = C(k − 1, r − 1) × p^r × (1 − p)^(k − r), for every integer k ≥ r.

**Where the formula comes from.** {X = k} = A ∩ B, with A: "exactly r − 1 successes in the first k − 1 trials" (binomial distribution, video 7) and B: "trial k is a success". A and B are independent (video 4), so P(X = k) = P(A) × P(B).

**Mean and variance.**

| Distribution | E(X) | V(X) |
|---|---|---|
| Geometric (r = 1) | 1/p | (1 − p)/p² |
| Negative binomial (r, p) | r/p | r × (1 − p)/p² |

- Geometric case, by the first trial (total expectation, video 13; memorylessness, video 8): E(G) = p × 1 + (1 − p) × (1 + E(G)), so p × E(G) = 1 and E(G) = 1/p. Likewise E(G²) = (2 − p)/p², then V(G) = E(G²) − E(G)² = (1 − p)/p² (shortcut formula, video 7).
- General case: X = G1 + G2 + … + Gr, r independent geometric waits placed end to end. Means add up, and so do variances (independence).

**Example.** Third sale with p = 0.2: P(X = 10) = C(9, 2) × 0.2³ × 0.8⁷ = 36 × 0.008 × 0.2097 ≈ 0.0604. E(X) = 3/0.2 = 15 calls; V(X) = 3 × 0.8/0.04 = 60; σ ≈ 7.75.

## 2. The hypergeometric distribution: drawing without replacement

**Definition.** A population of N objects contains K marked ones; n objects are drawn without replacement, all groups of n objects being equally likely. X = number of marked objects drawn.

P(X = k) = C(K, k) × C(N − K, n − k) / C(N, n).

**Where the formula comes from.** Equally likely case (video 1): favourable over possible. Possible: C(N, n). Favourable: C(K, k) × C(N − K, n − k) (multiplication principle, video 2).

**Mean and variance** (p = K/N):

- E(X) = n × K/N = n × p, proven with indicators: X = I1 + … + In, each P(Ij = 1) = K/N.
- V(X) = n × p × (1 − p) × (N − n)/(N − 1) (admitted here, checked on the example).

**Example.** 5 files audited out of 20, 4 of them fraudulent: C(20, 5) = 15,504. P(X = 0) = 4,368/15,504 ≈ 0.2817; P(X = 1) = 4 × 1,820/15,504 ≈ 0.4696; P(X ≥ 1) ≈ 0.7183. E(X) = 1; V(X) = 5 × 0.2 × 0.8 × 15/19 ≈ 0.6316.

## Common mistakes

- Negative binomial "in failures": Y = X − r, the number of failures before the r-th success. Then E(Y) = r × (1 − p)/p, not r/p. In Exam P, read the question.
- Using the binomial distribution for a draw without replacement: on the example, 5 × 0.2 × 0.8⁴ ≈ 0.4096 instead of 0.4696. The binomial is a good approximation only when N is very large compared with n.

## Exercises (answers)

| No. | Question | Answers |
|---:|---|---|
| 1.1 | Penalty scored with p = 0.4; X = kick of the 2nd goal | P(X = 2) = 0.16; P(X = 4) = 0.1728; E = 5; V = 7.5 |
| 1.2 | p = 0.25; Y = rejections before the 2nd approved file | P(Y = 3) ≈ 0.1055; E(Y) = 6; V(Y) = 24 |
| 2.1 | Which one is hypergeometric? | (B) number of hearts among 5 cards drawn from a 52-card deck |
| 2.2 | 10 detectors, 3 faulty, 4 tested without replacement | 1/6 ≈ 0.167; 0.3; 1.2 |
| Audience question | 10 files, 2 fraudulent, 3 audited: P(no fraud)? | C(8, 3)/C(10, 3) = 56/120 ≈ 0.4667 |

*Actu-Basics · Enlightening through numbers.*
