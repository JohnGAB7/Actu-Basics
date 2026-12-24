# Summary sheet · Probability path, video 16

**Continuous joint distributions, marginal and conditional distributions**

Prerequisites: video 9 (densities, integrals), video 11 (discrete pairs, margins, independence), video 13 (conditional distributions and expectations). Actu-Basics Insurance is a fictional company.

## 1. Joint density

- **Definition.** f(x, y) ≥ 0, **∬ f(x, y) dy dx = 1**, and **P((X, Y) ∈ A) = ∬_A f(x, y) dy dx**.
- **Method**: draw the region; for fixed x, integrate in y between the lower and upper bounds of the strip (which depend on x); then integrate in x.
- **Example 1.1**: f = x + y on [0, 1]²: ∫ (x + 1/2) dx = 1, it is a density.
- **Example 1.2**: P(Y ≤ X) = ∫ (3/2) x² dx = 1/2.
- **Constant**: c = 1 / (double integral without the constant). For c (x + 2y): c = 2/3.

## 2. Marginals and independence

- **f_X(x) = ∫ f(x, y) dy**, **f_Y(y) = ∫ f(x, y) dx**.
- **Independence** ⇔ **f(x, y) = f_X(x) × f_Y(y)** everywhere; the support is then a rectangle.
- **Example 2.1**: f = x + y: f_X(x) = x + 1/2, E(X) = 1/3 + 1/4 = 7/12; f_X f_Y ≠ f: dependent.

## 3. Conditional distributions

- **f_{Y|X}(y | x) = f(x, y) / f_X(x)** (if f_X(x) > 0); **E(Y | X = x) = ∫ y f_{Y|X}(y | x) dy**; the law of total expectation still holds.
- **Example 3.1**: f = x + y, X = 0.5: f(y | 0.5) = 0.5 + y; P(Y ≤ 0.5 | X = 0.5) = 0.375; E(Y | X = 0.5) = 7/12.

## Common mistakes

- Reusing the bounds of the support instead of those of the event (P(X + Y ≤ 1) ≠ 1: the strip stops at y = 1 − x).
- Concluding independence because the formula factors: f = 2 on the triangle 0 < y < x < 1 gives dependent variables (f_X = 2x, f_Y = 2(1 − y)).

## Exercises (answers)

1. **1.1 (MCQ)** f = c (x + 2y) on [0, 1]²: c = 2/3 (answer D).
2. **2.1** f = xy on [0, 1] × [0, 2]: f_X = 2x, f_Y = y/2, product = f: independent.
3. **3.1 (exam style)** f = 2 on 0 < y < x < 1: f_X(x) = 2x; Y | X = x uniform on [0, x], E(Y | X = x) = x/2; P(X + Y ≤ 1) = 2 × 1/4 = 1/2.
4. **Review** f = x + y: P(X + Y ≤ 1) = ∫ (1 − x²)/2 dx = 1/2 − 1/6 = 1/3; f_X(x) = x + 1/2.

Question for the audience: P(Y > 1/2) = 1 − (1/8 + 1/4) = 0.625.

*Actu-Basics · Enlightening through numbers.*
