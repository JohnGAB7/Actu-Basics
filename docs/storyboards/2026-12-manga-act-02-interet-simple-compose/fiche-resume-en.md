# Summary sheet · Actuarial path, video 2

**Simple and compound interest: growing a sum of money**

Prerequisites: percentages, powers, natural logarithm (high-school level); video 1 of the path. Annual rate, time in years. Actu-Basics Insurance is a fictional company; all figures are fictional.

## 1. Interest and simple interest

- **Definition.** Interest is the price paid for the use of a capital over a period. The annual interest rate i is one year's interest divided by the capital invested at the start of that year. The accumulated value A(t) is what capital C is worth after t years.
- **Simple interest**: each year earns the same interest C × i, computed on the starting capital only. **A(t) = C (1 + i t)**, where t may be a fraction of a year. Straight-line growth.
- **Example 1.1.** €2,000 at 5% for 3 years: €100 a year; 1 + 0.05 × 3 = 1.15; A(3) = 2,000 × 1.15 = **€2,300**.
- **Example 1.2.** Same loan over 9 months: t = 9/12 = 0.75; 1 + 0.05 × 0.75 = 1.0375; A = **€2,075**.

## 2. Compound interest

- **Definition.** Each year's interest is added to the capital and earns in turn: each year, the capital is multiplied by the accumulation factor (1 + i). **A(t) = C (1 + i)^t**.
- **Example 2.1.** €1,000 at 10%: 1,100; 1,210; 1,331; 1,464.10; **€1,610.51** = 1,000 × 1.1^5.
- **Example 2.2.** Over 5 years, simple interest €1,500, compound interest €1,610.51: a gap of **€110.51**, the interest on interest, which grows every year.
- **Example 2.3 (common thread).** The €1,200 Marvette pays in at 30, invested for 35 years at 3%: simple 1,200 × 2.05 = €2,460; compound 1.03^35 = 2.8139, A(35) = **€3,376.63**, about €917 more.

## 3. Finding a rate or a term

From A = C (1 + i)^t:

- **rate**: i = (A / C)^(1/t) − 1;
- **term**: t = ln(A / C) / ln(1 + i) (the logarithm brings the power down: ln(a^t) = t ln a);
- **doubling time**: t = ln 2 / ln(1 + i), whatever the starting capital.
- **Example 3.1.** €2,000 becomes €2,420 in 2 years: A/C = 1.21; 1 + i = 1.21^(1/2) = 1.1; **i = 10%**.
- **Example 3.2.** At 5%: t = ln 2 / ln 1.05 = 0.693147 / 0.048790 = **14.21 years**.

## Common mistakes

- Putting months in place of t: 2,000 × (1 + 0.05 × 9) = €2,900, absurd. Annual rate, so t = 9/12 = 0.75.
- Adding successive percentages: 1.1^5 is not 1.5 but 1.61051 (+61.051%).
- Dividing the total increase by the term: +20% in 4 years is not 5% a year compounded (1.05^4 = 1.2155); i = 1.2^(1/4) − 1 = 4.66%.

## Exercises (answers)

1. €1,500 at 4% simple interest, 2.5 years: 1,500 × 1.10 = **€1,650**.
2. €3,000 at 4% compound interest, 3 years: 1.04^3 = 1.124864; **€3,374.59** (versus €3,360 with simple interest).
3. €1,000 over 10 years: 5% simple gives €1,500; 4.5% compound gives **€1,552.97**: the compound offer earns more.
4. *Exam style.* €5,000 becomes €6,000 in 4 years. (a) i = 1.2^(1/4) − 1 = **4.66%**; (b) t = ln 2 / (ln 1.2 / 4) = 0.693147 / 0.045580 = **15.21 years**; (c) 5,000 × 1.2^(10/4) = **€7,887.20**.

**Key takeaway.** A(t) = C (1 + i t) under simple interest, A(t) = C (1 + i)^t under compound interest: successive percentages multiply, they do not add up. Question for viewers: at 4% compounded, how many years does it take for savings to double?
