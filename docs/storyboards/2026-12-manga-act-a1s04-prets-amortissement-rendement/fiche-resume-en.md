# Summary sheet · Actuarial path, video 6

**Loans, amortization and yield rates** (session A1 s04)

Prerequisites: factor v, annuity-immediate a<sub>n</sub>, accumulated value s<sub>n</sub> (video 3 "Compound interest and annuities certain"). Fictional examples.

## 1. The level payment

- **Definition (equation of value).** A loan L, repaid by n payments P at the end of each period at effective rate i: L = P a<sub>n</sub>, so P = L / a<sub>n</sub> = L i / (1 − (1 + i)^(−n)). Only at a zero rate is P = L / n.
- **Example 1.1.** €10,000 at 6% in 5 payments: a<sub>5</sub> = 4.212364; P = **€2,373.96** (not €2,000).
- **Example 1.2.** Total interest: 5 × 2,373.96 − 10,000 = **€1,869.82**.

## 2. Amortization schedule and outstanding balance

- **Definitions.** I<sub>k</sub> = i B<sub>k−1</sub>; principal repaid P − I<sub>k</sub>; B<sub>k</sub> = B<sub>k−1</sub> − (P − I<sub>k</sub>). Balance after k payments: prospective B<sub>k</sub> = P a<sub>n−k</sub>; retrospective B<sub>k</sub> = L (1 + i)^k − P s<sub>k</sub>. Both are equal.

| Payment | Interest | Principal repaid | Balance |
|---|---|---|---|
| 1 | €600.00 | €1,773.96 | €8,226.04 |
| 2 | €493.56 | €1,880.40 | €6,345.63 |
| 3 | €380.74 | €1,993.23 | €4,352.41 |
| 4 | €261.14 | €2,112.82 | €2,239.59 |
| 5 | €134.38 | €2,239.59 | €0.00 |

- **Example 2.2.** Balance after 2 payments: 2,373.964 × 2.673012 = 11,236 − 2,373.964 × 2.06 = **€6,345.63**.

## 3. Level principal repayment

- **Definition.** Each year, repay A = L / n of principal, plus interest on the balance: P<sub>k</sub> = A + i × (opening balance).
- **Example 3.1.** €10,000 at 6% over 5 years, A = €2,000: P<sub>1</sub> = **€2,600**, P<sub>5</sub> = **€2,120**; total interest **€1,800** (versus €1,869.82 with level payments).

## 4. Net present value and internal rate of return

- **Definitions.** NPV(j) = Σ C<sub>t</sub> / (1 + j)^t; the IRR is a rate j such that NPV(j) = 0. Positive NPV at the required rate: the project creates value.
- **Example 4.1.** Flows −1,000, +600, +600: NPV(10%) = **€41.32**; with x = 1/(1 + j), 600x² + 600x − 1,000 = 0, x = 0.884437, IRR = **13.0662%**.

## Common mistakes

- Computing interest on the original loan at every payment (€600 at the 3rd payment instead of €380.74).
- Dividing the loan by n (€2,000): this forgets the interest.
- Keeping an over-rounded payment when computing the balance: keep three decimals.

## Exercises (answers)

€1.6,000 at 4% in 3 payments: a<sub>3</sub> = 2.775091; P = **€2,162.09**.
2. Project −2,000, +1,200, +1,200: NPV(8%) = **€139.92**; flows = 2 × (−1,000; 600; 600), so IRR = **13.0662%**.
3. *Exam style.* €25,000 at 3.5%, 12 payments: (a) a<sub>12</sub> = 9.663334, P = **€2,587.10**; (b) B<sub>10</sub> = P a<sub>2</sub> = **€4,914.70**; (c) interest in the 11th payment 0.035 × 4,914.70 = **€172.01** (principal repaid €2,415.09).

**Key takeaway.** P = L / a<sub>n</sub>; I<sub>k</sub> = i B<sub>k−1</sub>; B<sub>k</sub> = P a<sub>n−k</sub>. Interest is always paid on what is still owed.
