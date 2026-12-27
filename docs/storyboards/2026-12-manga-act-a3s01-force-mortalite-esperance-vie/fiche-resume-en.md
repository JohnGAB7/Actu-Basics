# Summary sheet · Actuarial path, video 18

**Force of mortality and life expectancy: life table, Makeham, UDD** (Actuarial Lab session A3 s01)

Prerequisites: conditional probability (video 8); expectation of a discrete random variable (video 9); survival function, exponential, integral and antiderivative (video 10); derivative of the logarithm of a function (video 15). Examples from Actu-Basics Insurance, a fictitious company; the path's MK table (Makeham law, l(0) = 1,000,000, limiting age 116).

## 1. The life table

- **Definition.** l(x) = number of survivors at exact age x in a generation; **ₜpₓ = l(x + t) ÷ l(x)** (survival from x to x + t), **ₜqₓ = 1 − ₜpₓ**; for t = 1: pₓ and qₓ.
- **Proof.** P(alive at x + t | alive at x) = P(alive at x + t) ÷ P(alive at x) (video 8) = (l(x + t) ÷ l(0)) ÷ (l(x) ÷ l(0)) = l(x + t) ÷ l(x). Deferred death: **ₜ|qₓ = (l(x + t) − l(x + t + 1)) ÷ l(x) = ₜpₓ × qₓ₊ₜ**.
- **Example 1.1 (animation).** l(65) = 716,046, l(75) = 445,496: ₁₀p₆₅ = **0.6222**; ₁₀q₆₅ = 0.3778; 270,550 deaths between 65 and 75.
- **Example 1.2.** ₂p₆₅ = 672,905 ÷ 716,046 = **0.9398**; ₃q₆₅ = 1 − 0.9067 = **0.0933**; ₂|q₆₅ = 23,694 ÷ 716,046 = **0.0331** (33 in 1,000).

## 2. The force of mortality

- **Definition.** **μₓ = lim (ₕqₓ ÷ h) as h → 0 = −(d/dx) ln l(x)**; for small h, the probability of dying is about μₓ × h.
- **Proof.** ₕqₓ ÷ h = −(1 ÷ l(x)) × (l(x + h) − l(x)) ÷ h → −l′(x) ÷ l(x) = −(ln l)′(x) (video 15); integrating (video 10): ∫₀ᵗ μₓ₊ₛ ds = −ln(ₜpₓ), hence **ₜpₓ = exp(−∫₀ᵗ μₓ₊ₛ ds)**.
- **Example 2.1.** Constant μ = 0.02: ∫ = 0.2; ₁₀pₓ = e^(−0.2) = **0.8187**; ₁₀qₓ = 0.1813. Constant force: ₜpₓ = e^(−μ × t), the exponential distribution (video 10).

## 3. Mortality laws

- **Definition.** Gompertz: μₓ = B × cˣ (c > 1); **Makeham: μₓ = A + B × cˣ** (A: accidents, B × cˣ: ageing); De Moivre: l(x) = ω − x, **μₓ = 1 ÷ (ω − x)**.
- **Example 3.1 (animation).** The path's table: A = 0.00089, c = 1.1038; the Gompertz part doubles every **ln 2 ÷ ln c ≈ 7.0 years**; μ₆₅ = 0.0282, μ₇₅ = 0.0742.
- **Proof.** cˢ = e^(s × ln c) ⇒ ∫₀ᵗ cˢ ds = (cᵗ − 1) ÷ ln c; **ₜpₓ = exp(−A × t − B × cˣ × (cᵗ − 1) ÷ ln c)**.

## 4. Life expectancy

- **Definition.** K(x) = whole years still lived, T(x) = exact duration; **eₓ = E[K(x)] = Σₖ≥₁ ₖpₓ**; **e̊ₓ = E[T(x)]**, area under the survival curve; under uniform deaths (UDD), **e̊ₓ = eₓ + 1/2**.
- **Proof.** K = Σₖ≥₁ 1(K ≥ k) ⇒ E(K) = Σ P(K ≥ k) (video 9); K(x) ≥ k ⇔ alive at x + k. Recursion: ₖpₓ = pₓ × ₖ₋₁pₓ₊₁ ⇒ **eₓ = pₓ × (1 + eₓ₊₁)**.
- **Example 4.1 (animation).** Table 100, 90, 60, 20, 0: e₀ = 0.9 + 0.6 + 0.2 = **1.7**; UDD triangles = 1/2; e̊₀ = **2.2**.
- **Example 4.2.** p₆₅ = 0.97085; e₆₅ = 0.97085 × (1 + 11.686) = **12.316** years; e̊₆₅ = **12.816** years (twelve years and ten months).

## Common mistakes

- Dividing by l(0) instead of l(x): 672,905 ÷ 1,000,000 = 0.6729 is a newborn's survival to age 67.
- Keeping μ₆₅ for ten years: e^(−0.282) = 0.7543, while the true survival is 0.6222 (the force grows with age).
- Starting the sum for eₓ at k = 0: 13.316 instead of 12.316.

## Exercises (answers)

1. l(60) = 1,000, l(61) = 950, l(62) = 880, l(63) = 780: p₆₀ = **0.95**; ₃p₆₀ = **0.78**; q₆₁ = 70 ÷ 950 = **0.0737**.
2. Constant μ = 0.05: ₅pₓ = e^(−0.25) = **0.7788**; ₅qₓ = **0.2212**.
3. De Moivre, ω = 100: μ₆₀ = **0.025**; ₁₀p₆₀ = **0.75**; ₂₀p₆₀ = **0.5**.
4. Same table, l(64) = 0: e₆₀ = 0.95 + 0.88 + 0.78 = **2.61**; e̊₆₀ = **3.11** years.
5. *Exam style.* Makeham A = 0.0005, B = 0.00003, c = 1.1: μ₅₀ = 0.0005 + 0.00003 × 1.1⁵⁰ = **0.00402**; ∫₀¹⁰ μ = 0.005 + 0.00352 × 16.72 = 0.0639; ₁₀p₅₀ = e^(−0.0639) = **0.9381**.

**Key takeaway.** The force of mortality gives the risk at each instant; survival and life expectancy follow from it.
