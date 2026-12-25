# Integrals, antiderivatives and the fundamental theorem of calculus

Mathematics path, video 7 · "Foundations" step · Prerequisites: videos 5 (derivatives) and 6 (studying a function)

## 1. The integral, an area

**Definition.** f is continuous on [a, b]. We cut [a, b] into n slices of width Δx = (b − a) ÷ n, with xₖ = a + k × Δx. The integral ∫ₐᵇ f(x) dx is the limit, as n goes to infinity, of the sum of the areas f(xₖ) × Δx.

**Sign.** Above the axis, the area counts as plus; below the axis, it counts as minus.

| Property | Formula |
|---|---|
| Cutting | integral from a to c + integral from c to b = integral from a to b |
| Coefficient | ∫ₐᵇ k × f(x) dx = k × ∫ₐᵇ f(x) dx |
| Sum | ∫ₐᵇ (f(x) + g(x)) dx = ∫ₐᵇ f(x) dx + ∫ₐᵇ g(x) dx |
| Bounds | from a to a: 0; swapped bounds: change of sign |

**Example.** From 0 to 4, ∫ (2x + 1) dx = rectangle 4 × 1 + triangle (4 × 8) ÷ 2 = 4 + 16 = 20.

## 2. Antiderivatives

**Definition.** F is an antiderivative of f on an interval if F'(x) = f(x) for every x. All the others can be written F(x) + C.

**Why.** If F and G are two antiderivatives of f, (G − F)' = f − f = 0, so G − F is constant.

| f(x) | F(x) |
|---|---|
| xⁿ, with n ≠ −1 | xⁿ⁺¹ ÷ (n + 1) + C |
| 1 ÷ x, with x > 0 | ln x + C |
| exp(k × x), with k ≠ 0 | exp(k × x) ÷ k + C |
| u'(x) × exp(u(x)) | exp(u(x)) + C |

**Check.** Always differentiate your antiderivative: you must get f back.

## 3. The fundamental theorem of calculus

1. The accumulated area A(x), from a to x, is differentiable and **A'(x) = f(x)**.
2. For any antiderivative F of f, **∫ₐᵇ f(x) dx = F(b) − F(a)**, written [F(x)] between a and b.

**Idea of the proof.** Between x and x + h (h > 0), the slice of area lies between mₕ × h and Mₕ × h, where mₕ and Mₕ are the minimum and maximum of f on the slice. Divide by h, then let h go to 0: mₕ and Mₕ go to f(x), and so does the rate of change.

**Average value.** m = (1 ÷ (b − a)) × ∫ₐᵇ f(x) dx. The rectangle of height m has the same area as f.

**Example.** From 1 to 3, ∫ (3x² − 4x + 2) dx = F(3) − F(1) with F(x) = x³ − 2x² + 2x, which is 15 − 1 = 14.

## Common mistakes

- Thinking an integral is always positive: from −1 to 1, ∫ x dx = 0.
- Multiplying instead of dividing: an antiderivative of exp(3x) is exp(3x) ÷ 3, not 3 × exp(3x).
- Forgetting the lower bound when it is 0: from 0 to 2, ∫ exp(x) dx = exp(2) − 1, because exp(0) = 1.
- Taking the product of the antiderivatives as the antiderivative of a product.

## Exercises and answers

1. From 0 to 6, ∫ (x ÷ 2 + 1) dx, with geometry? **6 + 9 = 15.**
2. ∫ f = 5 from 0 to 2 and ∫ f = 9 from 0 to 6. Integral of 2 × f(x) + 1 from 2 to 6? **2 × 4 + 4 = 12.**
3. Exam style. From −2 to 3, integral of |x|? **2 + 4.5 = 6.5.**
4. Antiderivatives of 8x³ − 6x + 1? **2x⁴ − 3x² + x + C.**
5. For x > 0, antiderivative of 1 ÷ x² + 4 ÷ x that equals 2 at 1? **−1 ÷ x + 4 × ln x + 3.**
6. Exam style. An antiderivative of x × exp(x²)? **exp(x²) ÷ 2.**
7. From 0 to 2, ∫ (x³ + 2x) dx? **4 + 4 = 8.**
8. Average value of 6 ÷ x on [1, 4]? **2 × ln 4, about 2.77.**
9. Exam style. For which c is the integral of c × (2x − x²), from 0 to 2, equal to 1? **c × 4/3 = 1, so c = 3/4.**
10. Exam style. Actu-Basics Insurance (a fictional company) receives r(t) = 60t − 10t² files per day, from t = 0 to t = 6. Total and average? **30 × 36 − (10/3) × 216 = 360 files, so 60 per day.**
