# Summary sheet · Probability path, video 17

**Minimum, maximum and order statistics**

Prerequisites: video 7 (binomial distribution), videos 9 and 10 (exponential and uniform distributions), video 14 (distribution function), video 16 (independence). Actu-Basics Insurance is a fictional company.

## 1. Maximum

- X1, …, Xn independent with distribution function F, M = max: **M ≤ x ⇔ all Xi ≤ x**, so **F_M(x) = F(x)^n** and **f_M(x) = n × F(x)^(n−1) × f(x)**.
- **Example 1.1**: 3 delays uniform on [0, 10]: P(M ≤ 8) = 0.8³ = 0.512; f_M(x) = 3x²/1000; E(M) = 7.5 days.

## 2. Minimum

- m = min: **m > x ⇔ all Xi > x**, so **P(m > x) = (1 − F(x))^n** and **F_m(x) = 1 − (1 − F(x))^n**.
- **Independent exponentials** with parameters λ1, …, λn: **m follows the exponential distribution with parameter λ1 + … + λn** (the rates add up, not the means).
- **Uniform on [0, 10], n = 3**: E(min) = 10/4 = 2.5; E(max) = 30/4 = 7.5.

## 3. Order statistics

- X(1) ≤ X(2) ≤ … ≤ X(n); X(1) = min, X(n) = max.
- **X(k) ≤ x ⇔ at least k values ≤ x**; the number of values ≤ x follows B(n, F(x)): **P(X(k) ≤ x) = Σ_{j=k}^{n} C(n, j) × F(x)^j × (1 − F(x))^(n−j)**.
- **Example 3.1**: 3 uniforms on [0, 1]: P(X(2) ≤ 0.3) = 3 × 0.09 × 0.7 + 0.027 = 0.216; P(X(2) ≤ 0.5) = 0.5. For the uniform distribution on [0, 1], E(X(k)) = k/(n + 1) (admitted).

## Common mistakes

- Writing F^n for the minimum: F^n is the maximum; for the minimum, multiply the tails.
- Adding or averaging the means for the minimum of exponentials: the rates add up.

## Exercises (answers)

1. **1.1** 4 uniforms on [0, 1]: P(M > 0.9) = 1 − 0.9⁴ = 0.3439.
2. **2.1 (MCQ)** Exponentials with means 2 and 3: rate 1/2 + 1/3 = 5/6, mean of the minimum 6/5 = 1.2 years (answer C).
3. **2.2** 2 uniforms on [0, 1]: P(m ≤ 0.5) = 1 − 0.25 = 0.75.
4. **3.1 (exam style)** 4 uniforms on [0, 1]: P(X(3) ≤ 0.5) = 4/16 + 1/16 = 5/16 = 0.3125.
5. **Review** 3 exponentials with mean 6: m follows the exponential distribution with parameter 0.5; E(m) = 2 years; P(m ≤ 1) = 1 − e^(−0.5) ≈ 0.3935; E(max) = 6 × (1 + 1/2 + 1/3) = 11 years.

Question for the audience: 5 devices: E(m) = 6/5 = 1.2 years.

*Actu-Basics · Enlightening through numbers.*
