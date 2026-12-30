# Summary sheet · Probability path, video 6

**Random variables, probability distributions and expected value**

Prerequisites: videos 1 to 5 of the path. Fictional amounts. Actu-Basics Insurance is a fictional company.

## 1. Random variable and distribution

- **Random variable.** A function X : Ω → ℝ that assigns a real number to each outcome. Discrete: a finite number of values x1, …, xn.
- **Probability distribution.** pi = P(X = xi) for each value, with 0 ≤ pi ≤ 1 and **p1 + … + pn = 1** (the events X = xi form a partition).
- **Example 1.1.** Three coins, X = number of heads: 1/8, 3/8, 3/8, 1/8 for 0, 1, 2, 3.
- **Example 1.2.** Dice game (6: +5; 4 or 5: 0; 1, 2, 3: −2): P(G = −2) = 1/2, P(G = 0) = 1/3, P(G = 5) = 1/6.

## 2. Expected value

- **Definition.** **E(X) = x1 p1 + … + xn pn = Σ xi × pi**: average of the values weighted by their probabilities; average of the results over many trials; balance point of the bar chart.
- **Example 2.1.** Three coins: E(X) = 12/8 = 1.5.
- **Example 2.2.** Dice game: E(G) = −1 + 0 + 5/6 = −1/6 ≈ −0.17: unfavourable to the player.
- **Linearity (proven).** **E(aX + b) = a × E(X) + b**, since Σ (a xi + b) pi = a Σ xi × pi + b Σ pi and Σ pi = 1.

## Common mistakes

- Giving every value of X the same probability: with two coins, P(X = 1) = 2/4, not 1/3. Count outcomes, not values.
- Believing E(X) must be a possible value: E(X) = 1.5 heads is an average.
- Forgetting to check that the probabilities add up to 1.

## Exercises (answers)

1. **1.1** Urn 2 red, 3 blue, 2 balls at once: P(X = 0) = 3/10, P(X = 1) = 6/10, P(X = 2) = 1/10.
2. **1.2 (exam style)** Probabilities 0.1; 0.3; a; 0.2: (a) a = 0.4; (b) P(X ≥ 2) = 0.6; (c) P(X = 1 | X ≥ 1) = 0.3/0.9 = 1/3.
3. **2.1** Die: E(X) = 3.5; E(10X − 5) = 30.
4. **2.2 (exam style)** N: 0 (0.7), 1 (0.2), 2 (0.1): E(N) = 0.4; C = 500N + 100: E(C) = 300.
5. **2.3 (Exam P style MCQ)** P(X = x) proportional to x for 1, 2, 3: c = 1/6, E(X) = 14/6 = 7/3 ≈ 2.33 (answer B).
6. **Review** Claim 0 (0.90), 1,000 (0.08), 5,000 (0.02): valid distribution; pure premium E(X) = 180; with 30 of fees, E(X + 30) = 210.
7. **Audience question** Stake 1, win 10 on a double six: E(net gain) = 10/36 − 1 ≈ −0.72, unfavourable.

**Key takeaway.** E(X) = Σ xi × pi; E(aX + b) = a × E(X) + b. The expected value is the average of chance.
