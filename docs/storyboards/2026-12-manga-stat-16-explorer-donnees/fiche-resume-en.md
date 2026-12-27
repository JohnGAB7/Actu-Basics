# Exploring a data set from A to Z

Statistics path, video 16 · Skill S3.09 · Prerequisites: videos 6 to 14

## 1. The five-step method

**Definitions.** A **data set** is a table: one row per individual, one column per variable. **Exploring** it means summarizing and picturing these data to answer a question, without going beyond what they can tell us.

| Step | What we do | In the taxi study |
|---|---|---|
| 1. Question | Write it before any computation; list individuals, variables, types, units | How much does a taxi cost per year, and what does it depend on? |
| 2. Clean | Copies, impossible values, missing values | 14 rows, one copy removed, 40 years corrected to 4, one incomplete row: 12 complete rows |
| 3. Describe | A chart, a centre and a spread for each variable | x̄ = 120, σ = 55, Me = 135, IQR = 100 |
| 4. Relate | Two variables together, then look for the third one | r ≈ 0.94 and ŷ = 20x + 20 |
| 5. Conclude | Answer, with the limits | 20 more per year of age, from 1 to 9 years |

Costs in thousands of CFA francs. A correction is always justified by going back to the source.

## 2. Describing each variable

- **Categorical variable**: counts, percentages, bar chart. The mean of codes (1, 2, 3) is meaningless.
- **Quantitative variable**: histogram or box plot, then centre, spread, shape and outliers.
- **Skewed shape or outlier**: prefer the median and the interquartile range (IQR) to the mean and the standard deviation.

**Computations.** Quartiles of the 12 costs: 12 × 0.25 = 3, so Q₁ = (55 + 75) ÷ 2 = 65; Me = (120 + 150) ÷ 2 = 135; Q₃ = (160 + 170) ÷ 2 = 165. Variance: 36,300 ÷ 12 = 3,025, so σ = √3,025 = 55. Fences: 65 − 1.5 × 100 = −85 and 165 + 1.5 × 100 = 315: no outlying cost.

## 3. Relating two variables

| The two variables | Chart | Numbers |
|---|---|---|
| two categorical | contingency table | percentages |
| one of each | side-by-side boxes | Me and IQR |
| two quantitative | scatter plot | r and the line |

**Age and cost.** cov = 1,600 ÷ 12 ≈ 133.3; σₓ = √(80 ÷ 12) ≈ 2.58; r ≈ 133.3 ÷ (2.58 × 55) ≈ 0.94; a = 1,600 ÷ 80 = 20; b = 120 − 20 × 5 = 20.

**The highway or the age?** The Highway zone costs 160 on average, the City zone 80. But its taxis are 7 years old on average, against 3: the part linked to age is 20 × (7 − 3) = 80. At equal age, no gap remains.

**Proof.**

1. For each individual, the residual is e = y − (a × x + b), so y = a × x + b + e.
2. Add up over the n individuals of the group: Σy = a × Σx + n × b + Σe (a is factored out, b appears n times).
3. Divide by n: ȳ = a × x̄ + b + ē.
4. Write this for groups A and B, then subtract: ȳ(B) − ȳ(A) = a × x̄(B) − a × x̄(A) + (b − b) + (ē(B) − ē(A)).
5. Since b − b = 0, factoring out a: **ȳ(B) − ȳ(A) = a × (x̄(B) − x̄(A)) + (ē(B) − ē(A))**, that is raw gap = part linked to x + gap at equal x.

For the taxis: ē(City) = 80 − (20 × 3 + 20) = 0 and ē(Highway) = 160 − (20 × 7 + 20) = 0, so 80 = 20 × 4 + 0.

## Common mistakes

- Replacing an empty cell by 0: 1,440 ÷ 13 ≈ 110.8 instead of 1,440 ÷ 12 = 120. An unknown value is not zero.
- Taking two equal values for a copy: the identifier is what reveals a copy.
- Blaming the zone without comparing taxis of the same age.
- Predicting outside the data: at 20 years, the line announces 420, with no observation to support it.

## Exercises and answers

1. Customer 12 typed twice; a 12 kg car; two customers aged 30; February 31; a large real claim? **Remove the copy; check the car and the date at the source; keep the two customers and the large claim.**
2. 22 rows, displayed mean 45, one 50 is a copy and a 0 stands for an empty cell: true mean? **(990 − 50 − 0) ÷ 20 = 47.**
3. Water cans sold: 12, 14, 16, 17, 19, 20, 22, 50. Which centre? **x̄ = 21.25; Me = 18; Q₁ = 15, Q₃ = 21, fence 30: 50 is an outlier, prefer the median.**
4. Fuel coded 1, 2, 3, displayed mean 1.8? **Meaningless: give percentages.**
5. Mean rent: 90 for 40 m² (A), 195 for 70 m² (B), shared slope 3: gap at equal area? **105 − 3 × 30 = 15.**
6. Which sentence belongs in the conclusion? **"From age 1 to 9, one more year goes with about 20,000 F more."**
7. Exam style. Areas 1, 2, 3, 3, 4, 5 ha; bags 14, 14, 20, 20, 22, 30; plot 3 was typed twice? **Without the copy: ŷ = 4x + 8; 18 bags for 2.5 ha; no prediction at 20 ha, outside the data.**

Fictional data, made up for the lesson.
