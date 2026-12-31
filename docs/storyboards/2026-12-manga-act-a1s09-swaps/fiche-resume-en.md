# Summary sheet · Actuarial path, video 24

**Interest rate swaps: swap rate and market value** (session A1 s09)

Label: university content (swaps are no longer on the Exam FM 2027 syllabus).

Prerequisites: factor v (video 3), spot and forward rates (video 7). Fictional examples from Actu-Basics Insurance, a fictional company.

## 1. The swap and its rate

- **Definition.** On a notional N, at times 1 to n, the fixed payer pays N × R and receives N × (floating rate). R equalizes the two legs: R × Σ v<sub>t</sub> = Σ f<sub>t</sub> × v<sub>t</sub>, with v<sub>t</sub> = (1 + s<sub>t</sub>)^(−t).
- **Proof.** f<sub>t</sub> × v<sub>t</sub> = v<sub>t−1</sub> − v<sub>t</sub> (video 7), telescoping sum: Σ f<sub>t</sub> × v<sub>t</sub> = 1 − v<sub>n</sub>, hence **R = (1 − v<sub>n</sub>) ÷ Σ v<sub>t</sub>**.
- **Example 1.2.** Spots 3%, 3.5%, 4%: v = 0.970874; 0.933511; 0.888996; Σ v = 2.793381; R = 0.111004 ÷ 2.793381 = **3.9738%**.

## 2. Net payments and market value

- **Net payments** (fixed payer, N = 1,000,000): −9,738; +286; +10,334 (zero present value).
- **Value of a swap in progress.** V fixed payer = N × (R' − R) × Σ w t (w t: new factors, R': new swap rate).
- **Example 2.2.** One year later, spots 4% and 4.5%: Σ w = 1.877268; R' = 4.4890%; V = **+€9,671**.

## 3. Deferred swap and varying notional

- **Deferred** (times k + 1 to n): R = (v<sub>k</sub> − v<sub>n</sub>) ÷ Σ v<sub>t</sub>. Example: years 2 and 3 → 0.081878 ÷ 1.822507 = **4.4926%**.
- **Varying notional:** R = Σ N<sub>t</sub> × f<sub>t</sub> × v<sub>t</sub> ÷ Σ N<sub>t</sub> × v<sub>t</sub> (weighted average of forward rates).

## Common mistakes

- Taking the average of the spots (3.5%) or of the forward rates (4.00%).
- Swapping roles: the fixed payer **gains** when rates rise.
- Exchanging the notional: it is only used to compute interest.

## Exercises (answers)

1. 2-year swap: 0.066489 ÷ 1.904385 = **3.4914%**.
2. Notional 3, 2, 1 million: 0.206619 ÷ 5.668639 = **3.6449%**.
3. *Exam level.* Spots 2%, 3%, 4%, 5%: 1 − v4 = 0.177298; Σ v = 3.634687; R = **4.8779%**.

**Key takeaway.** A swap rate is an average of forward rates, weighted by the discount factors: R = (1 − v<sub>n</sub>) ÷ Σ v<sub>t</sub>.
