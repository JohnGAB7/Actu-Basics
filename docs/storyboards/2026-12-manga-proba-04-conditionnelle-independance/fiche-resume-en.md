# Summary sheet · Probability path, video 4

**Conditional probability and independence**

Prerequisites: videos 1 to 3 of the path (events, intersection, complement, counting, addition rule). Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. Conditional probability

- **Definition.** If P(B) ≠ 0: **P(A | B) = P(A ∩ B) / P(B)**. B becomes the new sample space.
- **Equally likely case (proof).** P(A | B) = card(A ∩ B) / card(B): count inside B only.
- **Example.** Die: P(6 | even) = (1/6) / (1/2) = 1/3.
- **Example 1.1 (two-way table).** 1,000 drivers: 200 young, 40 of whom had an accident; 800 others, 60 of whom did. P(accident | young) = 40/200 = 0.2; P(accident) = 100/1,000 = 0.1.
- **Multiplication rule.** **P(A ∩ B) = P(B) × P(A | B)**, read in time order.
- **Example 1.2.** Bag of 5 red and 3 green, two draws without replacement: 5/8 × 4/7 = 20/56 = 5/14 ≈ 0.357 (same result as with the combinations of video 2).

## 2. Independence

- **Definition.** A and B are independent if **P(A ∩ B) = P(A) × P(B)**; if P(B) ≠ 0, this is equivalent to P(A | B) = P(A): knowing B does not change the odds of A.
- **Example 2.1.** Die: A = even, B = {1, 2}: 1/6 = 1/2 × 1/3, independent. C = {1, 2, 3}: 1/6 ≠ 1/4, dependent.
- **Example 2.2.** 1,000 clients: 80 born in March, 8 of whom had an accident; 100 accidents in all. P(accident | March) = 0.1 = P(accident): independent.
- **Complements (proof).** If A and B are independent, so are Ā and B: P(Ā ∩ B) = P(B) − P(A) × P(B) = (1 − P(A)) × P(B). Likewise Ā and B̄.
- **Several independent trials.** P(A₁ ∩ … ∩ Aₙ) = P(A₁) × … × P(Aₙ). Example: no six in 4 rolls, (5/6)⁴.

## Common mistakes

- Swapping the condition: P(accident | young) = 0.2 but P(young | accident) = 40/100 = 0.4.
- Confusing disjoint and independent: two disjoint events with nonzero probabilities are always dependent (P(A ∩ B) = 0 ≠ P(A) × P(B)).
- Guessing independence "by eye" instead of computing it.

## Exercises (answers)

1. **1.1** Die, at least 5 given odd: 1/3.
2. **1.2 (exam style)** 30% smokers, P(claim | smoker) = 0.2, P(claim) = 0.12: (a) 0.06; (b) P(smoker | claim) = 0.5.
3. **2.1** P(A) = 0.4, P(B) = 0.5, independent: P(A ∩ B) = 0.2; P(A ∪ B) = 0.7.
4. **2.2 (exam style)** Three independent clients, p = 0.1: (a) 0.9³ = 0.729; (b) 0.271; (c) 3 × 0.1 × 0.9² = 0.243.
5. **Review** Sport 0.40, maths 0.25, both 0.10: (a) P(maths | sport) = 0.25; (b) 0.40 × 0.25 = 0.10: independent; (c) P(sport or maths) = 0.55.
6. **Audience question** Two coins, A = 1st heads, B = 2nd heads, C = both the same: pairwise independent (each pair: 1/4 = 1/2 × 1/2), but not mutually independent (P(A ∩ B ∩ C) = 1/4 ≠ 1/8).

**Key takeaway.** P(A | B) = P(A ∩ B) / P(B); independent ⇔ P(A ∩ B) = P(A) × P(B). After the bar, the new sample space: never swap it.
