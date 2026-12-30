# Summary sheet · Probability path, video 5

**Probability trees, total probability and Bayes' theorem**

Prerequisites: videos 1 to 4 of the path (conditional probability, multiplication rule). Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. Probability trees

- **Rules.** (1) The branches leaving the same node add up to 1. (2) On the second level, they are conditional probabilities. (3) Probability of a path = product of its branches: **P(B ∩ R) = P(B) × P(R | B)**.
- **Example 1.1.** Bus 0.7 / taxi 0.3; late 0.2 by bus, 0.1 by taxi: P(B ∩ R) = 0.14; P(T ∩ R) = 0.03; P(R) = 0.17.

## 2. Law of total probability

- **Partition.** B1, …, Bn with nonzero probabilities, pairwise disjoint, with union Ω (example: B and B̄).
- **Theorem.** **P(A) = P(B1) × P(A | B1) + … + P(Bn) × P(A | Bn)**: sum of the paths that lead to A.
- **Proof.** A = (A ∩ B1) ∪ … ∪ (A ∩ Bn), disjoint pieces; then the multiplication rule.
- **Example 2.1.** Uses 0.40 / 0.35 / 0.25; claim 0.05 / 0.08 / 0.12: P(S) = 0.02 + 0.028 + 0.03 = 0.078.

## 3. Bayes' theorem

- **Theorem.** If P(A) ≠ 0: **P(Bk | A) = P(Bk) × P(A | Bk) / P(A)**, with P(A) from total probability: one path divided by all the paths to A.
- **Proof.** Definition of P(Bk | A), then the multiplication rule in the numerator and total probability in the denominator.
- **Example 3.1.** P(passengers | claim) = 0.03 / 0.078 = 5/13 ≈ 0.385 (versus 0.25 before the claim).
- **Example 3.2.** Files: H 0.2, N 0.8; flagged 70% of H, 10% of N: P(F) = 0.22; P(H | F) = 0.14 / 0.22 = 7/11 ≈ 0.636.

## Common mistakes

- Reading a second-level branch as the probability of the path: 0.2 = P(R | B), but P(B ∩ R) = 0.14.
- Adding the rates without weighting them: 5% + 8% + 12% = 25% instead of 7.8%.
- Swapping the condition: P(S | T) = 0.12 but P(T | S) ≈ 0.385.

## Exercises (answers)

1. **1.1** Bag of 5 red and 3 green, two draws without replacement: (a) two green 3/28 ≈ 0.107; (b) one of each 15/28 ≈ 0.536.
2. **2.1** Groups 40% / 60%, rates 5% / 2%: P(S) = 0.032.
3. **2.2 (exam style)** Mangoes A 50%, B 30%, C 20%; damaged 0.1 / 0.2 / 0.3: (a) 0.17; (b) 0.83.
4. **3.1** A 20% (rate 10%), B 80% (rate 2%): P(S) = 0.036; P(A | S) = 5/9 ≈ 0.556.
5. **3.2 (Exam P style MCQ)** Groups 20/50/30%, rates 8/3/1%: P(S) = 0.034; P(A | S) = 8/17 ≈ 0.471 (answer D).
6. **Review** Disease 1%, test positive for 95% of the ill and 5% of the healthy: (a) P(+) = 0.059; (b) P(M | +) ≈ 0.161; (c) out of 10,000 people, 95 ill positives versus 495 healthy positives.
7. **Audience question** Second positive test (independent): start from 0.161 → P(M | ++) ≈ 0.785.

**Key takeaway.** P(A) = Σ P(Bi) × P(A | Bi); P(Bk | A) = P(Bk) × P(A | Bk) / P(A). Bayes: one path divided by all the paths.
