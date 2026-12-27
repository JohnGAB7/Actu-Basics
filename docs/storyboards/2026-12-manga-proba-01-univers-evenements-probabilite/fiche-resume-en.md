# Summary sheet · Probability path, video 1

**Random experiments, sample spaces, events and the definition of probability**

Prerequisites: fractions and percentages (Statistics path, videos 4 and 5). Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. Sample spaces and events

| Term | Definition | Example (a die) |
|---|---|---|
| Random experiment | all possible results are known, not the one that will occur | rolling a die |
| Outcome | one possible result | 4 |
| Sample space Ω | the set of all outcomes | Ω = {1, 2, 3, 4, 5, 6} |
| Event | a subset of the sample space; it occurs if the outcome obtained belongs to it | A = "even" = {2, 4, 6} |
| Sure, impossible | the whole of Ω; the empty set ∅ | |

- **Complement** Ā ("not A"): the outcomes not in A. **A ∩ B**: A and B at the same time. **A ∪ B**: A or B (one, the other or both). **Disjoint**: A ∩ B = ∅.
- **Example 1.1.** A coin: {H, T}, 2 outcomes. A die: 6 outcomes. Two coins: {HH, HT, TH, TT}, 4 outcomes (HT and TH are two different outcomes).
- **Example 1.2.** A = {2, 4, 6}, B = "at least 4" = {4, 5, 6}: Ā = {1, 3, 5}; A ∩ B = {4, 6}; A ∪ B = {2, 4, 5, 6}.

## 2. Defining a probability

- **Definition (finite sample space of n outcomes).** A probability distribution gives each outcome ωᵢ a number pᵢ ≥ 0, with p₁ + … + pₙ = 1. For an event A: P(A) = sum of the pᵢ of the outcomes in A.
- **Three readings.** Symmetry (interchangeable outcomes, a die); frequency (share of cases over very many trials: f = n_A / n settles near P(A), 7/10 = 0.7 then 498/1,000 = 0.498 for a coin); degree of belief (the weather forecast).
- **Properties.** P(∅) = 0; 0 ≤ P(A) ≤ 1; if A and B are disjoint, P(A ∪ B) = P(A) + P(B); **P(Ā) = 1 − P(A)**.
- **Proof of the complement rule.** A ∩ Ā = ∅ and A ∪ Ā = Ω, so P(A) + P(Ā) = sum of all the pᵢ = P(Ω) = 1.
- **Example 2.2 (loaded die).** P(6) = 0.25, the other 5 faces have probability p: 5p + 0.25 = 1, p = 0.75/5 = 0.15. P(even) = 0.15 + 0.15 + 0.25 = 0.55.

## 3. Equally likely outcomes

- **Definition.** The n outcomes all have the same probability. Then **P(A) = card(A) / card(Ω)** = favourable cases / possible cases.
- **Proof.** n × p = 1 so p = 1/n; P(A) = card(A) × 1/n.
- **Example 3.1.** Fair die: multiple of 3 = {3, 6}, 2/6 = 1/3 ≈ 0.33; prime number = {2, 3, 5}, 3/6 = 1/2.
- **Example 3.2.** Two dice: 6 × 6 = 36 equally likely pairs. Double: 6/36 = 1/6; no double: 1 − 6/36 = 30/36 = 5/6.

## Common mistakes

- Confusing disjoint and complementary: {1} and {6} are disjoint, but the complement of {1} is {2, 3, 4, 5, 6}.
- Judging a probability on a single case: 70% rain and a dry day is not a mistake (about 3 days out of 10 without rain).
- Using "favourable / possible" with outcomes that are not equally likely: the 11 sums of two dice are not equally likely; P(sum = 12) = 1/36, not 1/11.

## Exercises (answers)

1. **1.1** Wheel with 8 sectors, A "even", B "multiple of 3": Ω = {1, …, 8}; A = {2, 4, 6, 8}; B = {3, 6}; Ā = {1, 3, 5, 7}; A ∩ B = {6}; A ∪ B = {2, 3, 4, 6, 8}.
2. **1.2 (exam style)** Two coins, A "at least one head", B "the same": A = {HH, HT, TH}, B = {HH, TT}, Ā = {TT}; A ∩ B = {HH} ≠ ∅: not disjoint.
3. **2.1** 500 thefts among 12,500 motorbikes: 500/12,500 = 0.04 = 4%; reading: frequency.
4. **2.2 (exam style)** Claims 0, 1, 2, 3 with probabilities 0.60, 0.25, c, 0.05: (a) c = 1 − 0.60 − 0.25 − 0.05 = 0.10; (b) P(at least 1) = 1 − 0.60 = 0.40; (c) P(at most 1) = 0.60 + 0.25 = 0.85.
5. **3.1** 5 red, 3 blue, 2 green: P(not red) = (3 + 2)/10 = 1/2.
6. **3.2 (exam style)** Two dice: (a) P(sum = 7) = 6/36 = 1/6; (b) P(sum ≥ 10) = (3 + 2 + 1)/36 = 6/36 = 1/6; (c) P(sum ≠ 7) = 1 − 1/6 = 5/6 ≈ 83%.
7. **Audience question** Three dice: 27 ways to get 10, 25 to get 12 (out of 216): 10 comes up more often.

**Key takeaway.** P(Ā) = 1 − P(A). With equally likely outcomes, P(A) = favourable cases / possible cases; before counting, check that the cases are equally likely.
