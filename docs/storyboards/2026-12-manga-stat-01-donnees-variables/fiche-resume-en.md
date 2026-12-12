# Summary sheet · Statistics path, video 1

**Describing a study: population, sample, variables and measurement scales**

Prerequisites: end of high school (fractions, percentages, mean). Actu-Basics Insurance is a fictional company.

## 1. Population, unit, sample, variable

| Concept | Definition | Example (motorbike taxis, Lomé) |
|---|---|---|
| Population | every unit the study targets, size N | the 5,000 customers |
| Statistical unit ω | one observed element of the population | one customer |
| Sample | the part of the population actually observed, size n | the 200 respondents |
| Variable X | for each unit, a value or a category | satisfaction from 1 to 5 |
| Observation X(ω) | the value of X for one given unit | "4" for Koffi |

- **Sampling fraction**: n/N. Here, 200/5,000 = 2/50 = 4/100 = 0.04 = 4%.
- **Target population**: the one we want to describe. **Covered population**: the one we can reach.
- **Coverage error**: the gap between the target and the covered population. Example: an app survey leaves out people without a smartphone.

## 2. Types of variables and measurement scales

- **Nominal**: categories with no order (city). **Ordinal**: ordered categories (satisfaction 1 to 5).
- **Discrete**: values you count (number of claims). **Continuous**: any value in an interval (amount, duration).

| Scale | What makes sense | Allowed summaries |
|---|---|---|
| Nominal | = and ≠ | counts, mode |
| Ordinal | also < | median, quantiles |
| Interval | also differences x₁ − x₂ (zero is a convention) | mean, standard deviation |
| Ratio | also ratios x₁/x₂ (true zero) | "twice as much" |

- **Proof.** An affine change of unit y = ax + b (a > 0) keeps ratios of differences: (y₁ − y₂)/(y₃ − y₄) = (x₁ − x₂)/(x₃ − x₄). It does not keep ratios: y₁/y₂ ≠ x₁/x₂ as soon as b ≠ 0. Example: 20 °C / 10 °C = 2, but in Fahrenheit 68/50 = 1.36, and in kelvins 293.15/283.15 ≈ 1.035.
- **Ratio scale** (b = 0): 300,000 F / 150,000 F = 2 = €457.35 / €228.67. The ratio does not depend on the currency.
- **Ordinal scale**: recoding the categories while keeping their order can flip the order of the means, not that of the medians (with an odd number of answers, the median is an observed answer).

## 3. Table, key, granularity, frequency

- **Table**: one row = one unit, one column = one variable, one cell = one observation. **Key**: the column that identifies each row, with no duplicates. **Granularity**: what one row stands for (a policy, a claim…).
- **Exposure**: how long a policy is covered, in years (6 months = 0.5 policy-year).
- **Claim frequency = number of claims ÷ total exposure.** Example: 1 + 1 + 0.5 + 1 + 0.25 + 0.75 = 4.5 policy-years and 4 claims, so 4/4.5 = 8/9 ≈ 0.89.

## Common mistakes

1. Confusing the population (N = 5,000) with the sample (n = 200).
2. Taking the variable for the unit: the unit is the customer, satisfaction is the variable.
3. Averaging a nominal code (1 = Dakar, 2 = Abidjan…): report counts and the mode.
4. Saying "20 °C is twice as hot as 10 °C": on an interval scale, only differences make sense.
5. Dividing by the number of policies instead of the exposure: 4/6 ≈ 0.67 is wrong, 4/4.5 ≈ 0.89 is right.
6. Confusing frequency with the share of policies that had a claim (3/6): two different granularities.

## Key takeaway

First: population, unit, granularity, scale. Only then do you calculate.
