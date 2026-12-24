# Change over time: index numbers and moving averages

Statistics path, video 15 · Skill S3.08 · Prerequisites: videos 5, 7 and 12

## 1. Successive changes and average rate

**Definitions.** A **time series** is the list of the values of one quantity at regular dates. **Rate of change**: t = (y₁ − y₀) ÷ y₀; **multiplier**: 1 + t = y₁ ÷ y₀.

- **Chaining**: multiply the multipliers. +25%, +44%, −4%: 1.25 × 1.44 × 0.96 = 1.728, so +72.8% (not +65%).
- **Average rate m** over n periods: (1 + m)ⁿ = yₙ ÷ y₀, so m is the n-th root of the overall multiplier, minus 1. Here ∛1.728 = 1.2: +20% per year. Four dates make three periods.

## 2. Index numbers

| | Formula | Example |
|---|---|---|
| Simple base 100 index | I = 100 × yₜ ÷ y₀ | mangoes 500 F then 650 F: 130 |
| Changing the base | 100 × index at date t ÷ index at the new base | 100 × 130 ÷ 120 ≈ 108.3 |
| Laspeyres (base quantities) | L = 100 × Σ(p₁ × q₀) ÷ Σ(p₀ × q₀) | 100 × 19,500 ÷ 15,000 = 130 |
| Paasche (recent quantities) | P = 100 × Σ(p₁ × q₁) ÷ Σ(p₀ × q₁) | 100 × 15,000 ÷ 12,000 = 125 |
| Real value | nominal × 100 ÷ price index | 180,000 × 100 ÷ 125 = 144,000 F |

**Proof.** L is the mean of the indices of the goods, weighted by their share in base spending: (5 × 130 + 8 × 140 + 2 × 90) ÷ 15 = 130.

## 3. Moving averages

**Additive model**: y = trend T + season S + noise e; over a full cycle, the S add up to zero.

- **Odd order k = 2a + 1**: mean of the k values centred on t.
- **Order 4 (quarters)**: Mₜ = (½yₜ₋₂ + yₜ₋₁ + yₜ + yₜ₊₁ + ½yₜ₊₂) ÷ 4.
- **Rule**: order = length of the cycle (4 quarters, 12 months, 7 days). The season vanishes and a straight-line trend is kept exactly.
- **Adjusted value** = observed value − seasonal effect (mean gap to the trend).

## Common mistakes

- Adding successive percentages, or taking their mean.
- Reading 120 then 130 as +10%: these are 10 index points, so +8.3%.
- Comparing two quarters of different seasons: compare with the same quarter of the year before.

## Exercises and answers

1. 800 F, +15% then −10%? **828 F, so +3.5%.**
2. 4,000 policies in 2021, 5,324 in 2024: average annual rate? **10%.**
3. Index 112 in 2022, 140 in 2025: change? **+25%.**
4. 5 notebooks (400 F then 500 F), 20 pens (100 F then 110 F): Laspeyres? **117.5.**
5. 8, 11, 14, 5, 11: moving averages of order 3? **11, 10, 10.**
6. Quarters 10, 14, 22, 12, 14: centred average of order 4 and gap of the 3rd? **15 and +7.**
7. Daily visits, a dip every Sunday: which order? **7.**
8. Exam style. Average claim cost 200,000 F (2023) then 242,000 F (2025), price index 110; claims 28, 42, 50, 36, 36? **10% per year; 220,000 F in real terms; moving average 40, the 3rd quarter is 10 above.**

Fictional data, made up for the lesson.
