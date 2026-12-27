# Summary sheet · Actuarial path, video 20

**Life annuities: annuity-due, temporary, deferred, immediate and ä = (1 − A) ÷ d** (Actuarial Lab session A3 s03)

Prerequisites: annuity-certain due and the discount rate d = i ÷ (1 + i) (video 3); expectation, variance and Var(a × X + b) = a² × Var(X) (video 9); life table, ₖpₓ and the curtate lifetime K (video 18); pure endowment, whole life Aₓ and ²Aₓ (video 19). Examples from Actu-Basics Insurance, a fictional company; path's table MK and a fictional valuation rate of 2.5%.

## 1. The life annuity-due

- **Definition.** Pays 1 today then 1 on each birthday as long as the policyholder aged x is alive (payments at the start of the year): **äₓ = Σₖ≥₀ vᵏ × ₖpₓ = Σₖ≥₀ ₖEₓ**.
- **Proof.** Iₖ = 1 if alive at x + k, 0 otherwise; Y = Σ vᵏ × Iₖ; E(Iₖ) = 1 × ₖpₓ + 0 × ₖqₓ = ₖpₓ; the expectation of a sum is the sum of expectations, so äₓ = Σ vᵏ × ₖpₓ.
- **Example 1.1 (animation).** Table 100, 90, 60, 20, 0 at 5%: survivals 1; 0.9; 0.6; 0.2 (sum 2.7 = 1 + e₀); discounted 1 + 0.85714 + 0.54422 + 0.17277: **ä₀ ≈ 2.5741**.
- **Example 1.2.** Path's table, 3 years at 65: 1 + 0.97561 × 695,175 ÷ 716,046 + 0.95181 × 672,905 ÷ 716,046 = 1 + 0.94717 + 0.89447 = **2.8416** (annuity-certain: 2.9274).

## 2. Temporary, deferred and immediate annuities

- **Definitions.** Temporary **äₓ:ₙ = Σₖ₌₀ⁿ⁻¹ vᵏ × ₖpₓ**; deferred by n years **ₙ|äₓ = Σₖ≥ₙ vᵏ × ₖpₓ**; immediate (end of year) **aₓ = äₓ − 1**.
- **Proof.** k = n + j; vⁿ⁺ʲ = vⁿ × vʲ and ₙ₊ⱼpₓ = ₙpₓ × ⱼpₓ₊ₙ; factor out vⁿ × ₙpₓ: **ₙ|äₓ = ₙEₓ × äₓ₊ₙ** and **äₓ = äₓ:ₙ + ₙ|äₓ**.
- **Example 2.1 (animation).** Toy table, cut at 2 years: ä₀:₂ = 1.8571; ₂|ä₀ = 0.54422 × 1.3175 = 0.7170; total 2.5741.
- **Example 2.2.** Path's table: ä₆₅:₁₀ = 7.6504; ₁₀|ä₆₅ = 0.48603 × 6.9547 = 3.3802; **ä₆₅ = 11.0306**.

## 3. The link with whole life insurance

- **Proof.** Death in year K + 1: Y = 1 + v + … + v^K; (1 − v) × Y = 1 − v^(K+1) and 1 − v = d; Y = (1 − Z) ÷ d with Z = v^(K+1); taking expectations **äₓ = (1 − Aₓ) ÷ d**, i.e. **Aₓ = 1 − d × äₓ**.
- **Example 3.1.** Toy table: d = 0.047619; (1 − 0.8774225) ÷ 0.047619 = **2.5741**, as the sum of the bars.
- **Example 3.2.** Marvette, 65: d = 0.024390; ä₆₅ = (1 − 0.73096) ÷ 0.024390 = 11.0306; €12,000 a year for life: **€132,367**. At 1%: ä₆₅ = 12.3102, i.e. €147,722 (€15,355 more).

## 4. The risk of an annuity

- **Proof.** Y = 1 ÷ d − Z ÷ d; Var(a × X + b) = a² × Var(X); Var(Z) = ²Aₓ − Aₓ²; **Var(Y) = (²Aₓ − Aₓ²) ÷ d²**.
- **Example 4.1.** Var(Z) = 0.55043 − 0.73096² = 0.01613; d² = 0.00059488; Var(Y) = **27.11**; standard deviation **5.21** for a mean of 11.03.

## Common mistakes

- Forgetting the certain payment at date 0: 1.8416 instead of 2.8416.
- Deferring by plain discounting: v¹⁰ × ä₇₅ = 5.4330 instead of ₁₀E₆₅ × ä₇₅ = 3.3802.
- Dividing by i instead of d: 10.7616 instead of 11.0306.
- Rounding a small variance too early: 0.0015 gives 0.6615 instead of 0.6604.

## Exercises (answers)

1. pₓ = 0.98, ₂pₓ = 0.95, 4%, €100 for 3 years: 1 + 0.94231 + 0.87833 = 2.82064; **€282.06**.
2. €12,000 a year for life at the end of the year at 65: a₆₅ = 10.0306; **€120,367**.
3. Single premium at 45 for €12,000 a year from 65: 0.47248 × 11.0306 = 5.21174; **€62,541**.
4. 4%, äₓ = 15: Aₓ = 1 − 0.038462 × 15 = **0.4231**.
5. *Exam level.* Toy table, 5%, age 0: ä₀ = **2.5741**; Var(Z) = 0.77136772 − 0.87742247² = 0.00149753; Var(Y) = 0.66041; standard deviation **0.8127**.

**Key takeaway.** A life annuity is a stack of pure endowments, and the exact reverse of a whole life insurance.
