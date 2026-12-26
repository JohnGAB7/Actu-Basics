# Scatter plots and the correlation coefficient

Statistics path, video 13 · Skills S3.04 and S3.05 · Prerequisites: videos 1 to 12

## 1. Scatter plot

**Definition.** Two quantitative variables x and y are measured on n individuals. The scatter plot is the set of the n points (xᵢ, yᵢ). The **mean point** is G(x̄, ȳ).

**Describing a cloud, four questions:** direction (up, down, none), shape (straight, curved, groups), strength (points tight or spread out), isolated points.

## 2. Covariance

cov(x, y) = (1/n) Σ (xᵢ − x̄) × (yᵢ − ȳ) = (1/n) Σ xᵢ × yᵢ − x̄ × ȳ

**Where does the faster formula come from?** (xᵢ − x̄) × (yᵢ − ȳ) = xᵢ × yᵢ − xᵢ × ȳ − x̄ × yᵢ + x̄ × ȳ. On average, the last three terms give − x̄ × ȳ − x̄ × ȳ + x̄ × ȳ = − x̄ × ȳ.

- Positive: x and y tend to move the same way. Negative: opposite ways.
- cov(x, x) is the variance of x. cov(a × x + b, y) = a × cov(x, y): its **size depends on the units**.

| Hours x | Mark y | x − 6 | y − 12 | Product |
|---|---|---|---|---|
| 2 | 7 | −4 | −5 | 20 |
| 4 | 13 | −2 | 1 | −2 |
| 6 | 11 | 0 | −1 | 0 |
| 8 | 14 | 2 | 2 | 4 |
| 10 | 15 | 4 | 3 | 12 |

Sum: 34. Covariance: 34 ÷ 5 = 6.8.

## 3. Linear correlation coefficient

r = cov(x, y) ÷ (σₓ × σᵧ), with −1 ≤ r ≤ 1. Example: r = 6.8 ÷ (√8 × √8) = 0.85.

- The **sign** gives the direction, the **distance from zero** the strength of the linear link. r = 1 or −1: points on a line.
- **Why −1 ≤ r ≤ 1?** The z-scores, u = (x − x̄) ÷ σₓ and v = (y − ȳ) ÷ σᵧ, have mean 0 and variance 1 (video 9). The mean of u² is 1, that of v² is 1, and that of u × v is r.
  - (u − v)² = u² − 2u × v + v²: its mean, 1 − 2r + 1, is never negative, so r ≤ 1.
  - (u + v)² = u² + 2u × v + v²: its mean, 1 + 2r + 1, is never negative, so r ≥ −1.
- r has no units: it does not change if y becomes a × y + b with a > 0, and changes sign if a < 0.

## Common mistakes

- Joining the points of a scatter plot.
- Judging the strength of the link from the size of the covariance.
- Reading r = 0.85 as "85%", or thinking that a negative r is a weak link.
- Believing that r = 0 means "no link": a curve can give r = 0.
- Computing r without looking at the plot: one isolated point can move it from 0 to 0.86.
- A strong link does not prove a cause (video 14).

## Exercises and answers

1. Areas 20, 30, 40, 50, 60 and rents 50, 60, 90, 80, 120: mean point? **G(40, 80), going up.**
2. Nine students with mean point (5, 11), a tenth at (15, 1): new mean point? **(6, 10).**
3. Covariance of the areas and rents? **1,600 ÷ 5 = 320.** Coefficient r? **320 ÷ √(200 × 600) ≈ 0.92.**
4. n = 10, Σx = 50, Σy = 80, Σ x × y = 460: covariance? What if x is tripled? **6; 18.**
5. Also Σx² = 290 and Σy² = 890: r? **6 ÷ (2 × 5) = 0.6.**
6. Altitude and temperature, r = −0.85: conclusion? **Strong linear link, going down.**
7. Exam style. Thousand km 5, 10, 15, 20, 25; costs 40, 70, 50, 60, 80: r? What if costs rise by 10%? **70 ÷ √(50 × 200) = 0.7; r does not change.**
