# Summary sheet · Actuarial path, video 5

**Perpetuities and varying annuities** (session A1 s03)

Prerequisites: factor v, annuity-immediate and annuity-due (video 3 "Compound interest and annuities certain"). Fictional examples.

## 1. Perpetuities

- **Definitions.** A perpetuity-immediate pays 1 at the end of each year, forever: a<sub>∞</sub> = 1 / i (limit of a<sub>n</sub> = (1 − v^n)/i, since v^n tends to 0). A perpetuity-due pays from today: ä<sub>∞</sub> = 1 / d = 1 + 1 / i.
- **Example 1.1.** A scholarship of €10,000 a year, forever, at 5%: 10,000 / 0.05 = **€200,000** (after 50 years, only €182,559.25 has built up).
- **Example 1.2.** First scholarship paid today: 10,000 × (1 + 1/0.05) = **€210,000**.
- **Intuition.** The capital C = 1/i earns exactly i × C = 1 each year, without ever being touched.

## 2. Arithmetic annuities

- **Definitions.** (Ia)<sub>n</sub> pays 1, 2, …, n at times 1 to n; (Da)<sub>n</sub> pays n, n − 1, …, 1.
  (Ia)<sub>n</sub> = (ä<sub>n</sub> − n v^n) / i; (Da)<sub>n</sub> = (n − a<sub>n</sub>) / i; check: (Ia)<sub>n</sub> + (Da)<sub>n</sub> = (n + 1) a<sub>n</sub>.
- **Example 2.1.** €1,000, 2,000, 3,000, 4,000 at 5%: 952.38 + 1,814.06 + 2,591.51 + 3,290.81 = **€8,648.76** = 1,000 (Ia)<sub>4</sub>.
- **Example 2.2.** At 5% over 10 years: ä<sub>10</sub> = 8.107822; 10 v¹⁰ = 6.139133; (Ia)<sub>10</sub> = **39.37378**.
- **Example 2.3.** a<sub>10</sub> = 7.721735; (Da)<sub>10</sub> = **45.56530**; 39.37378 + 45.56530 = 84.93908 = 11 × a<sub>10</sub>.

## 3. Geometric annuities and growing perpetuity

- **Definition.** Payments 1, (1 + g), (1 + g)², … at times 1 to n: PV = [1 − ((1 + g)/(1 + i))^n] / (i − g). Forever, if g < i: PV<sub>∞</sub> = 1 / (i − g).
- **Example 3.1.** Indexed pension of €1,000 (+2% a year) for 10 years at 5%: (1.02/1.05)¹⁰ = 0.748357; PV = **€8,388.11** (without indexation: €7,721.73).
- **Example 3.2.** €1,000 growing by 3% a year, forever, at 5%: 1,000 / 0.02 = **€50,000**.

## Common mistakes

- Forgetting the first payment of a perpetuity-due: 1/d = 1 + 1/i, not 1/i.
- Using 1/(i − g) when g ≥ i: at 2.5% with g = 3%, you would get −€200,000, which is absurd; the value is infinite and the formula does not apply.
- Confusing (Ia)<sub>n</sub> (increasing payments) and (Da)<sub>n</sub> (decreasing payments).

## Exercises (answers)

1. Capital for €2,400 a year forever, from next year, at 4%: 2,400 / 0.04 = **€60,000** (check 60,000 × 0.04 = 2,400).
2. At 3%, payments 1, 2, …, 8: (Ia)<sub>8</sub> = (7.230283 − 6.315274) / 0.03 = **30.5003**.
3. *Exam style.* €1,000 in one year, then +3% a year forever: (a) at 5% **€50,000**; (b) at 2.5%: g > i, infinite value, formula out of range; (c) without growth, at 5%: **€20,000**.

**Key takeaway.** a<sub>∞</sub> = 1/i; ä<sub>∞</sub> = 1 + 1/i; PV<sub>∞</sub> = 1/(i − g), only if g < i.
