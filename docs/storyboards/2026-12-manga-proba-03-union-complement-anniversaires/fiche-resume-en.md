# Summary sheet · Probability path, video 3

**The addition rule, the complement rule and the birthday problem**

Prerequisite: videos 1 and 2 of the path (complement, equally likely outcomes, lists n^k, arrangements, combinations). Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. The addition rule

- **Rule.** For any two events: **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)** (the intersection is counted twice in the sum). If A and B are disjoint, P(A ∪ B) = P(A) + P(B).
- **Proof.** A ∪ B = (A \ B) ∪ B, disjoint; and P(A \ B) = P(A) − P(A ∩ B).
- **Three events (Exam P).** P(A ∪ B ∪ C) = P(A) + P(B) + P(C) − P(A ∩ B) − P(A ∩ C) − P(B ∩ C) + P(A ∩ B ∩ C).
- **Example 1.1.** 52 cards, heart (13) or face card (12), 3 heart face cards: 13 + 12 − 3 = 22; P = 22/52 = 11/26 ≈ 0.42.
- **Example 1.2.** Car 0.60, home 0.45, both 0.25: P(at least one) = 0.80; neither: 0.20.
- **Example 1.3.** Health 0.50, life 0.40, travel 0.30; pairs 0.20, 0.15, 0.10; all three 0.05: 1.20 − 0.45 + 0.05 = 0.80.

## 2. The complement rule: "at least one"

- **Method.** P(at least one) = 1 − P(none).
- **Example 2.1 (Méré).** At least one six in 4 rolls: 1 − 5⁴/6⁴ = 1 − 625/1,296 = 671/1,296 ≈ 0.518.
- **Example 2.2.** At least one double six in 24 rolls of two dice: 1 − (35/36)²⁴ ≈ 0.491.

## 3. The birthday problem

- **Model.** 365 equally likely days (no 29 February), unrelated dates: 365^n equally likely lists; all dates different: 365 × 364 × … × (365 − n + 1).
- **Formula.** **P(at least two share) = 1 − 365 × 364 × … × (365 − n + 1) / 365^n**.
- **Values.** n = 3: 0.0082; n = 10: 0.117; n = 23: 0.507; n = 50: 0.970.

## Common mistakes

- Adding without subtracting the intersection: 0.60 + 0.45 = 1.05 > 1, impossible.
- "4 rolls, so 4/6": the events are not disjoint (7 rolls would give 7/6).
- Confusing "two students share" with "someone shares my birthday": with 23 students, 253 pairs, but only 1 − (364/365)²² ≈ 0.059 for my date.

## Exercises (answers)

1. **1.1** Die, even or multiple of 3: 3/6 + 2/6 − 1/6 = 2/3.
2. **1.2 (exam style)** P(A) = 0.7, P(B) = 0.5, P(A ∪ B) = 0.85: (a) 0.35; (b) P(A only) = 0.35; (c) P(neither) = 0.15.
3. **2.1** Three coins, at least one head: 1 − 1/8 = 7/8.
4. **2.2 (exam style)** 3-digit code: (a) at least one 7: 1 − 729/1,000 = 0.271; (b) at least one repeated digit: 1 − 720/1,000 = 0.28.
5. **3.1** Four friends, weekdays: 1 − 840/2,401 ≈ 0.650.
6. **3.2 (exam style)** Five friends, months: (a) 12⁵ = 248,832; (b) 95,040; (c) 1 − 95,040/248,832 ≈ 0.618.
7. **Review** Class of 23: (a) 253 pairs; (b) ≈ 0.507; (c) at least one student born on the teacher's birthday: 1 − (364/365)²³ ≈ 0.061.
8. **Question for viewers** 41 people are needed to pass 90% (0.903).

**Key takeaway.** P(A ∪ B) = P(A) + P(B) − P(A ∩ B); P(at least one) = 1 − P(none). You read "at least"? Use the complement.
