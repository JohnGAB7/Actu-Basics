# Summary sheet · Probability path, video 18

**Conditional variance and mixtures**

Prerequisites: video 7 (variance), video 8 (Poisson distribution), video 13 (conditional expectation, total expectation). Actu-Basics Insurance is a fictional company.

## 1. Conditional variance

- **V(Y | X = x) = E(Y² | X = x) − E(Y | X = x)²**: the variance of the conditional distribution; before X is known, V(Y | X) is a random variable.
- **Example 1.1** (table of videos 11 and 13): V(Y | X = 0) = 0.24; V(Y | X = 1) = 2/9; V(Y | X = 2) = 0.25.

## 2. Law of total variance

- **V(X) = E(V(X | Y)) + V(E(X | Y))**: spread within groups + spread between groups (proven with the law of total expectation).
- **Check**: 0.2367 + 0.0033 = 0.24 = V(Y).

## 3. Mixtures

- Group i chosen with probability pi, then X from distribution Fi: **F(x) = Σ pi Fi(x)**, **f = Σ pi fi**, **E(X^k) = Σ pi Ei(X^k)**; **V(X) = E(X²) − E(X)²** (never Σ pi Vi).
- **Example 3.1**: 80% exponential with mean 1,000, 20% with mean 5,000: E = 1,800; E(X²) = 11,600,000; V = 8,360,000; P(X > 3,000) = 0.8 × e^(−3) + 0.2 × e^(−0.6) ≈ 0.1496.
- **Mixed Poisson**: V(N) = E(L) + V(L) > E(N): overdispersion.

## Common mistakes

- Taking the mean of the variances as the total variance: V(E(X | Y)) is missing.
- Confusing a mixture with a weighted sum 0.8 X1 + 0.2 X2: weight the probabilities and the moments, not the variables.

## Exercises (answers)

1. **2.1** A (60%): 100, variance 400; B (40%): 300, variance 900: E = 180; E(V) = 600; V(E) = 9,600; V = 10,200.
2. **3.1 (MCQ)** 50/50 mixture of U[0, 2] and U[0, 4]: P(X ≤ 1) = 0.25 + 0.125 = 0.375 (answer B).
3. **3.2 (exam style)** N | L Poisson(L), L uniform on [0, 2]: E(N) = 1; V(N) = 1 + 4/12 = 4/3.
4. **Review** Careful 70% Poisson(0.2), risky 30% Poisson(1.5): E(N) = 0.59; E(V) = 0.59; V(E) = 0.703 − 0.3481 = 0.3549; V(N) = 0.9449 > 0.59: not a Poisson distribution (overdispersion).

Question for the audience: same mean 0.59 for everyone: V(N) = 0.59 (Poisson distribution).

*Actu-Basics · Enlightening through numbers.*
