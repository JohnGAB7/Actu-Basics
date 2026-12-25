# Quantiles, quartiles, interquartile range and box plots

Statistics path, video 8 · Skills S2.06 and S2.07 · Prerequisites: videos 1 to 7

## 1. Quantiles and quartiles

**Definition.** A quantile of order p (between 0 and 1) is a value q such that at least a share p of the values is ≤ q and at least a share 1 − p is ≥ q. Q₁: p = 0.25. Median: p = 0.5. Q₃: p = 0.75. Percentiles: p = 0.01, 0.02, …

**Method.** Sort the values x₍₁₎ ≤ … ≤ x₍ₙ₎, then compute n × p.

| n × p | Quantile | Example |
|---|---|---|
| not whole | round up: x₍ₖ₎ | 11 × 0.25 = 2.75: Q₁ = x₍₃₎ |
| whole, equal to k | (x₍ₖ₎ + x₍ₖ₊₁₎) ÷ 2 | 12 × 0.25 = 3: Q₁ = (x₍₃₎ + x₍₄₎) ÷ 2 |

Other rules exist (French high schools: x₍ₖ₎ even when n × p is whole; spreadsheets: interpolation). In an exam, follow the rule given.

**Grouped table.** In the class [a, b[ where the cumulative frequency reaches p: q = a + (b − a) × (p − F(a)) ÷ (F(b) − F(a)). Example: 10 + 10 × 0.10 ÷ 0.35 ≈ 12.9 minutes.

## 2. Spread

- **Range**: largest value − smallest. Sensitive to a single extreme value.
- **Interquartile range**: Q₃ − Q₁, the width of the middle half. Robust.
- If y = a × x + b with a > 0: the quartiles become a × Q + b, and the interquartile range is multiplied by a (b has no effect).

| Bus wait (min) | Mean | Median | Range | Q₁; Q₃ | Interquartile range |
|---|---|---|---|---|---|
| Line A | 10 | 10 | 8 | 8; 12 | 4 |
| Line B | 10 | 10 | 18 | 3; 17 | 14 |

## 3. Box plot

Box from Q₁ to Q₃, line at the median. Fences: Q₁ − 1.5 × (Q₃ − Q₁) and Q₃ + 1.5 × (Q₃ − Q₁). The whiskers stop at the last values located between the fences. Beyond them, the value is an **outlier** (a dot): examine it, do not erase it.

## Common mistakes

- Counting ranks without sorting the values first.
- Subtracting the ranks (9 − 3) instead of the values (12 − 8).
- Believing that a long part of the box holds more values: each part holds about one quarter.

## Exercises and answers

1. Marks 12, 5, 9, 15, 8, 17, 11: quartiles? **8; 11; 15.**
2. Claims 12, 15, 18, 20, 24, 30, 36, 45, 60, 95: median, Q₁, 90th percentile? **27; 18; 77.5.**
3. Prices 300, 350, 400, 450, 500, 650, 900: range, interquartile range? **600 F; 300 F.**
4. Q₁ = 50, Q₃ = 90, raised by 10%, then a fixed cost of 5? **60; 104; interquartile range 44.**
5. Minimum 2, quartiles 5, 6 and 12, maximum 15: share between 6 and 12? **About 25%.**
6. Q₁ = 20, Q₃ = 32: are 48 and 55 outliers? **Upper fence 50: no, yes.**
7. Exam style. Claims 20, 25, 30, 40, 45, 50, 55, 60, 70, 75, 80, 100, 110, 120, 210? **Q₁ = 40, median 60, Q₃ = 100, interquartile range 60, fences −50 and 190, 210 is an outlier, whiskers at 20 and 120.**
