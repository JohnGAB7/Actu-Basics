# Summary sheet · Probability path, video 2

**Counting: the multiplication rule, permutations and combinations**

Prerequisite: video 1 of the path (sample spaces, equally likely outcomes, complement rule). Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. The multiplication rule

- **Definition.** k successive choices; the 1st has n1 possibilities, then, whatever that choice, the 2nd has n2, and so on. Total: **N = n1 × n2 × … × nk**. "Then" becomes "times"; in a tree, the number of paths is multiplied at each stage.
- **Addition rule.** Cases that exclude each other ("or") are added.
- **Lists with repetition.** k items chosen out of n, repetition allowed: **n^k**.
- **Example 1.1.** 3 means of transport then 2 streets: 3 × 2 = 6 journeys.
- **Example 1.2.** 2 starters, 3 mains, 2 desserts: 2 × 3 × 2 = 12 menus.
- **Example 1.3.** 3-digit padlock: 10³ = 1,000 codes; P(right code on 1st try) = 1/1,000.

## 2. Factorials, permutations, arrangements

- **Factorial.** n! = n × (n − 1) × … × 2 × 1; 0! = 1. Example: 5! = 120; 10! = 3,628,800.
- **Permutations.** n distinct objects can be ordered in **n!** ways.
- **Arrangements** (order matters, no repetition): **P(n, k) = n × (n − 1) × … × (n − k + 1) = n! / (n − k)!**.
- **Proof.** Multiply and divide by (n − k)!: the numerator becomes n!.
- **Example 2.1.** Podium of 3 out of 8 runners: 8 × 7 × 6 = 336 = 8!/5! = 40,320/120.
- **Example 2.3.** 4 friends on 4 chairs: 4! = 24 seatings; Lina and Cubo side by side: 3! × 2 = 12; P = 1/2.

## 3. Combinations

- **Definition.** A subset with k elements of a set with n elements (no order, no repetition): **C(n, k) = n! / (k! (n − k)!)**, read "n choose k".
- **Proof.** Count the ordered lists P(n, k); each group appears k! times: C(n, k) = P(n, k) / k!. Example: 3 files out of 5: 60 / 6 = 10.
- **Properties.** C(n, 0) = C(n, n) = 1; C(n, 1) = n; C(n, k) = C(n, n − k).
- **Example 3.1.** 3 delegates out of 10: 720 / 6 = 120 (versus 720 committees with roles).
- **Example 3.2.** Bag of 5 red and 3 green, 2 marbles drawn together: C(5, 2) / C(8, 2) = 10/28 = 5/14 ≈ 0.357.

## Method: which formula?

| Situation | Order? | Repetition? | Count |
|---|---|---|---|
| Padlock code | yes | yes | n^k |
| Podium | yes | no | n!/(n − k)! |
| Group, committee | no | no | n!/(k!(n − k)!) |

## Common mistakes

- Multiplying cases that exclude each other: rice (3 sauces) **or** pasta (2 sauces) = 3 + 2 = 5 dishes, not 6.
- Forgetting there is no repetition: codes with 3 different digits = 10 × 9 × 8 = 720, not 1,000.
- Counting order inside a group: committee of 3 out of 10 = 120, not 720. Test: if I swap two elements, does the result change?

## Exercises (answers)

1. **1.1** 3 T-shirts, 4 trousers, 2 pairs of shoes: 3 × 4 × 2 = 24 outfits.
2. **1.2 (exam style)** Plates of 2 letters + 3 digits: (a) 26² × 10³ = 676,000; (b) P(3 identical digits) = 6,760 / 676,000 = 1/100.
3. **2.1** President, secretary, treasurer out of 10: 10 × 9 × 8 = 720.
4. **2.2 (exam style)** Random 4-digit code: (a) 5,040 codes with different digits; (b) P = 0.504; (c) P(at least one repeated digit) = 0.496.
5. **3.1** 6 friends, handshakes: C(6, 2) = 15.
6. **3.2** Lottery, 5 numbers out of 49: C(49, 5) = 1,906,884 tickets.
7. **3.3 (exam style)** 12 files, 4 suspicious, 3 drawn: C(12, 3) = 220; (a) P(none) = 56/220 = 14/55 ≈ 0.255; (b) P(at least one) = 41/55 ≈ 0.745; (c) P(exactly one) = 4 × 28 / 220 = 28/55 ≈ 0.509.
8. **Review** 6 girls, 4 boys, 3 delegates: (a) 120; (b) P(exactly 2 girls) = 15 × 4 / 120 = 1/2; (c) P(at least one girl) = 1 − 4/120 = 29/30.
9. **Question for viewers** Class of 30: C(30, 2) = 435 handshakes.

**Key takeaway.** P(n, k) = n!/(n − k)!; C(n, k) = n!/(k!(n − k)!). Before counting: does order matter? Is repetition allowed?
