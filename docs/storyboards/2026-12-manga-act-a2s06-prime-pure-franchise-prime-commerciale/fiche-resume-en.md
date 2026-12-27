# Summary sheet · Actuarial path, video 13

**Pure premium, deductible and gross premium: limit, loading, ratios** (Actuarial Lab session A2 s06)

Prerequisites: simple pure premium (video 1), conditional probability (video 8), expected value (video 9), exponential distribution, survival S(x) = e^(−x/θ), memorylessness and mean = area under the survival curve (video 10), expected value of a sum and safety margin (video 11), E[S] = E[N] × E[X] (video 12). Examples from Actu-Basics Insurance, a fictional company.

## 1. The pure premium

- **Definition.** Mean yearly claim cost of a policy: **π = E[S] = E[N] × E[X]** (mean frequency × mean severity).
- **Example 1.1.** 0.08 claim a year, €2,500 on average: π = 0.08 × 2,500 = **€200**.
- **Real fact** (Assuralia, motor liability 2025): 4.56% × €4,865 ≈ €221.84 for an average premium of €328 before taxes: claims are about **68%** of the premium.

## 2. The deductible

- **Definition.** Deductible d: the insurer pays **(X − d)+ = max(X − d, 0)**, the policyholder keeps min(X, d), and X = min(X, d) + (X − d)+.
- **Proof** (two cases, video 12; survival and memorylessness, video 10; expected value of a sum, video 11). E[(X − d)+] = P(X ≤ d) × 0 + P(X > d) × E[X − d | X > d]; P(X > d) = e^(−d/θ); E[X − d | X > d] = θ; so **E[(X − d)+] = θ × e^(−d/θ)** and E[min(X, d)] = θ × (1 − e^(−d/θ)).
- **Definition.** Loss elimination ratio (LER) = E[min(X, d)] ÷ E[X] = **1 − e^(−d/θ)** for the exponential.
- **Example 2.1.** θ = 2,500, d = 250: mean payment 2,500 × e^(−0.1) = €2,262.09; π = 0.08 × 2,262.09 = **€180.97**; LER = **9.52%**.
- **Example 2.2 (animation, areas under the survival curve).** d = 1,000: payment €1,675.80, policyholder's part €824.20, LER = 32.97%, π = **€134.06**.

## 3. The limit

- **Definition.** Limit u: the insurer pays min(X, u). Deductible d and limit u: **payment = min(X, u) − min(X, d)** (0 below d; X − d between d and u; u − d above).
- **Proof.** min(X, u) − min(X, d) = (X − d)+ − (X − u)+ (three cases); by linearity and chapter 2: **E[payment] = θ × (e^(−d/θ) − e^(−u/θ))**; with no deductible: θ × (1 − e^(−u/θ)).
- **Example 3.1 (animation).** d = 250, u = 10,000: 2,500 × (e^(−0.1) − e^(−4)) = €2,216.30; π = **€177.30**.
- **Example 3.2.** Limit of €10,000 alone: 2,500 × (1 − e^(−4)) = €2,454.21; share removed e^(−4) = **1.83%** (little on average, but the whole extreme tail).

## 4. The gross premium and the ratios

- **Definition.** Safety loading η (as a % of π), expenses c (as a % of P): **P = π × (1 + η) ÷ (1 − c)**.
- **Proof.** P = π + η × π + c × P ⇒ P − c × P = π × (1 + η) ⇒ P × (1 − c) = π × (1 + η) ⇒ P = π × (1 + η) ÷ (1 − c).
- **Example 4.1.** π = €180.97, η = 15%, c = 30%: P = 180.97 × 1.15 ÷ 0.70 = **€297.31**; loss ratio = 0.70 ÷ 1.15 = 60.87%; combined ratio = 60.87% + 30% = **90.87%** (below 100%: underwriting profit).

## Common mistakes

- Taking E[X] as the pure premium: the frequency is forgotten (€2,500 instead of €200).
- Computing E[X] − d: a small claim gives 0, never a negative payment (€1,500 instead of €1,675.80).
- Multiplying by (1 + c) instead of dividing by (1 − c): €270.55, of which €81.17 of expenses; €189.39 remain < €208.12 needed.

## Exercises (answers)

1. 0.05 claim a year, €3,000 on average: π = **€150**.
2. Frequency 0.1, θ = 1,500, d = 300: π = 0.1 × 1,500 × e^(−0.2) = **€122.81**; LER = **18.13%**; mean payment per paid claim = **€1,500** (memorylessness).
3. Same policy, limit €4,500: 1,500 × (e^(−0.2) − e^(−3)) = €1,153.42; π = **€115.34**.
4. *Exam style.* Frequency 0.1, θ = 1,500, d = 300, u = 6,000, η = 10%, c = 20%: payment 1,500 × (e^(−0.2) − e^(−4)) = €1,200.62; π = €120.06; P = 120.06 × 1.10 ÷ 0.80 = **€165.08**; loss ratio = 72.73%.

**Key takeaway.** The price of a policy starts from the mean loss paid by the insurer, then adds safety and covers the expenses.
