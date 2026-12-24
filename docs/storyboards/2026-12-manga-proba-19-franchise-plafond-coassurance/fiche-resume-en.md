# Summary sheet · Probability path, video 19

**Probability and insurance: deductibles, policy limits and coinsurance**

Prerequisites: video 6 (mean), videos 9 and 10 (exponential and uniform distributions), video 14 (survival function). Actu-Basics Insurance is a fictional company.

## 1. Mean from the survival function

- For positive X, **E(X) = ∫₀^∞ S(x) dx**, with S(x) = P(X > x): the mean is the area under the survival curve (each slice dx of loss counts with probability S(x)).

## 2. Deductible d

- Payment per loss: **Y_L = (X − d)+ = max(X − d, 0)**; **E(Y_L) = ∫_d^∞ S(x) dx**.
- Payment per payment: **E(Y_P) = E(X − d | X > d) = E(Y_L) / S(d)**.
- **Example 1.1**: exponential with mean 1,000, d = 500: E(Y_L) = 1,000 × e^(−0.5) ≈ 606.53; E(Y_P) = 1,000 (memoryless property).

## 3. Maximum covered loss u (policy limit)

- **Y_L = (min(X, u) − d)+**, **E(Y_L) = ∫_d^u S(x) dx**; maximum payment (policy limit) L = u − d.
- **Example 2.1**: E(min(X, 3,000)) = 1,000 (1 − e^(−3)) ≈ 950.21; with d = 500: 1,000 (e^(−0.5) − e^(−3)) ≈ 556.74.

## 4. Coinsurance c

- Order: limit the loss to u, subtract the deductible, multiply by c: **Y_L = c (min(X, u) − d)+**, **E(Y_L) = c ∫_d^u S(x) dx**.

## Common mistakes

- Writing E((X − d)+) = E(X) − d: the payment is never negative (606.53, not 500).
- Using the payment limit L as the upper bound of the integral: the bound is u = d + L.

## Exercises (answers)

1. **1.1** Loss uniform on [0, 2,000], d = 500: E(Y_L) = 562.5; P(X > 500) = 0.75; E(Y_P) = 750.
2. **2.1** Same loss, d = 500, u = 1,500: E(Y_L) = 937.5 − 437.5 = 500.
3. **3.1 (MCQ)** Exponential with mean 1,000, d = 500, c = 80%: 0.8 × 606.53 ≈ 485.22 (answer B).
4. **3.2 (exam style)** Uniform on [0, 2,000], d = 500, u = 1,500, c = 90%: E(Y_L) = 450; E(Y_P) = 450 / 0.75 = 600.
5. **Review** Exponential with mean 1,000, d = 500, u = 3,000, c = 80%: E(Y_L) = 800 (e^(−0.5) − e^(−3)) ≈ 445.39; E(Y_P) = 800 (1 − e^(−2.5)) ≈ 734.33.

Question for the audience: exponential with mean 1,000, deductible 1,000: expected payment per payment = 1,000 (memoryless property).

*Actu-Basics · Enlightening through numbers.*
