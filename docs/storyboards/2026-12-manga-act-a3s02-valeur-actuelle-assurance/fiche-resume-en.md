# Summary sheet · Actuarial path, video 19

**Present value of life insurance: pure endowment, term, whole life** (Actuarial Lab session A3 s02)

Prerequisites: discounting and the factor v (video 3); expectation and variance of a discrete variable, Var = E[X²] − E[X]² (video 9); law of large numbers (video 11); life table, ₜpₓ and ₖ|qₓ (video 18). Examples from Actu-Basics Insurance, a fictional company; path's table MK (Makeham law) and a fictional valuation rate of 2.5%.

## 1. Present value and pure endowment

- **Definition.** At the valuation rate i, **v = 1 ÷ (1 + i)**. The actuarial present value of a contract is **the expectation of the discounted payment**, E[payment × v^date]. Paying 1 at date t with probability p is worth v^t × p. Over many independent policyholders, the average discounted cost gets close to it (law of large numbers, video 11).
- **Proof.** Pure endowment: Z = vⁿ if the policyholder is alive at x + n, 0 otherwise; E(Z) = vⁿ × ₙpₓ + 0 × ₙqₓ, so **ₙEₓ = vⁿ × ₙpₓ = vⁿ × l(x + n) ÷ l(x)**.
- **Example 1.1 (animation).** 1,000 policyholders aged 65; ₁₀p₆₅ = 0.6222: 622 survivors receive €1 at 75; v¹⁰ = 0.7812: investing **€486** is enough; per policyholder, ₁₀E₆₅ = 0.7812 × 0.6222 = **0.4860**.
- **Example 1.2.** €50,000 benefit at 75: v¹⁰ = 0.78120; ₁₀E₆₅ = 0.48603; net single premium **€24,302** (without death risk: €39,060).

## 2. Term insurance

- **Definition.** Pays 1 at the end of the year of death, if death occurs before x + n. **A¹ₓ:ₙ = Σₖ₌₀ⁿ⁻¹ vᵏ⁺¹ × ₖ|qₓ**, with ₖ|qₓ = d(x + k) ÷ l(x) and d(x) = l(x) − l(x + 1).
- **Proof.** K(x) = whole years still lived; death in year K + 1, paid at date K + 1; Z = v^(K+1) if K ≤ n − 1; P(K = k) = ₖ|qₓ (video 18); E(Z) = Σ vᵏ⁺¹ × P(K = k).
- **Example 2.1 (animation).** Table 100, 90, 60, 20, 0 at 5%: ₀|q₀ = 0.1 and ₁|q₀ = 0.3; 0.1 × v = 0.09524 and 0.3 × v² = 0.27211; **A¹₀:₂ ≈ 0.3673**; pure endowment ₂E₀ = 0.6 × v² = 0.54422; endowment insurance **≈ 0.9116**.
- **Example 2.2.** Path's table, 3 years: (20,871 × v + 22,270 × v² + 23,694 × v³) ÷ 716,046 = (20,362 + 21,197 + 22,002) ÷ 716,046 = **0.0888**; for €100,000: €8,877.

## 3. Whole life, endowment and deferred whole life

- **Definitions.** Whole life **Aₓ = Σₖ≥₀ vᵏ⁺¹ × ₖ|qₓ** (up to ω); endowment **Aₓ:ₙ = A¹ₓ:ₙ + ₙEₓ**; deferred **ₙ|Aₓ = ₙEₓ × Aₓ₊ₙ**; net single premium = benefit × present value.
- **Proof.** Endowment: death before x + n and survival to x + n exclude each other, we add. Deferred: ₙ₊ⱼ|qₓ = ₙpₓ × ⱼ|qₓ₊ₙ (video 18), vⁿ⁺ʲ⁺¹ = vⁿ × vʲ⁺¹, we factor out vⁿ × ₙpₓ. Hence **Aₓ = A¹ₓ:ₙ + ₙEₓ × Aₓ₊ₙ** and, for n = 1, the recursion **Aₓ = v × (qₓ + pₓ × Aₓ₊₁)**.
- **Example 3.1 (animation).** Toy table, whole life: probabilities 0.1; 0.3; 0.4; 0.2; A₀ = 0.09524 + 0.27211 + 0.34554 + 0.16454 ≈ **0.8774**.
- **Example 3.2.** Recursion: A₁ = (30 × v + 40 × v² + 20 × v³) ÷ 90 = 0.91255; A₀ = v × (0.1 + 0.9 × 0.91255) = 0.952381 × 0.92130 = **0.8774**.
- **Example 3.3.** Path's table: ₁₀|A₆₅ = 0.4860 × 0.8304 = 0.4036; A₆₅ = 0.3274 + 0.4036 = **0.7310**; benefit €100,000: **€73,096**; A₄₀ = 0.4605.
- **Example 3.4 (animation).** A₆₅ is 1 at a zero rate, 0.8781 at 1%, 0.7310 at 2.5%: going from 2.5% to 1% raises the premium by about **20%** (€87,812 instead of €73,096).

## 4. Variance of the present value

- **Definition.** Z = v^(K+1), A = E(Z); ²Aₓ = whole life computed with v² instead of v, at rate j = (1 + i)² − 1; **Var(Z) = ²Aₓ − (Aₓ)²**.
- **Proof.** Var(Z) = E(Z²) − E(Z)² (video 9); Z² = (v²)^(K+1); E(Z²) = Σ (v²)ᵏ⁺¹ × ₖ|qₓ = ²Aₓ; v² = 1 ÷ (1 + j).
- **Example 4.1.** j = 5.0625%; ²A₆₅ = 0.55043; Var = 0.55043 − 0.53430 = **0.01613**; standard deviation 0.1270, i.e. **€12,700** for €100,000.

## Common mistakes

- Forgetting survival (ₙEₓ = vⁿ = 0.7812) or discounting (ₙpₓ = 0.6222): both are needed, 0.4860.
- Paying at the start of the year: 0.1 + 0.3 × v = 0.3857 instead of 0.3673; a death in year k + 1 is paid at date k + 1.
- Writing ₁₀|A₆₅ = A₆₅ × ₁₀E₆₅ = 0.3553: age moves on, it is A₇₅, hence 0.4036.
- Taking ²A for A²: the variance would be zero; ²A₆₅ = 0.5504, not 0.5343.

## Exercises (answers)

1. Survival 0.8 over 10 years, 3%: v¹⁰ = 0.74409; ₁₀Eₓ = 0.59527; premium for €50,000: **€29,764**.
2. qₓ = 0.02, 4%: A¹ₓ:₁ = 0.02 ÷ 1.04 = **0.019231**; premium for €100,000: **€1,923.08**.
3. l = 1,000, 980, 950; 5%: A¹ₓ:₂ = **0.04626**; ₂Eₓ = **0.86168**; endowment **0.90794**.
4. *Exam style.* Toy table, 5%, whole life at age 0: A₀ = **0.87742**; ²A₀ = 0.77137; Var = 0.77137 − 0.76987 = 0.0015; standard deviation **0.0387**.

**Key takeaway.** A life insurance is worth the sum of its possible payments, discounted and weighted by their probability.
