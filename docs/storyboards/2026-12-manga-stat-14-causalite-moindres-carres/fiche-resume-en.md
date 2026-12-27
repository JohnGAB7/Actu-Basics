# Correlation or causation, and the least squares line

Statistics path, video 14 · Skills S3.06 and S3.07 · Prerequisites: videos 1 to 13

## 1. Correlation or causation

**Definitions.** X is a **cause** of Y if changing X, all other things being equal, changes Y. Z is a **confounder** (common cause) if Z acts on both X and Y: X and Y can then be correlated even if X does not act on Y.

**Four explanations to test** when you see a correlation: X acts on Y; Y acts on X (reverse causation); Z acts on both; chance. Best evidence: a randomized experiment. Otherwise: compare like with like, check that the cause comes before the effect, look for a mechanism.

**Example.** Iced juices and power cuts: r = 40 ÷ √(450 × 4.5) ≈ 0.89 over eight weeks, but r = 0 in cool weeks and r = 0 in very hot weeks. The common cause is the heat.

## 2. Least squares line

It is the line y = a × x + b that makes the sum of squared residuals S(a, b) = Σ (yᵢ − (a × xᵢ + b))² as small as possible.

| | Formula | Example (temperature, juices) |
|---|---|---|
| Slope | a = cov(x, y) ÷ σₓ² = r × σᵧ ÷ σₓ | 40 ÷ 8 = 5 |
| Intercept | b = ȳ − a × x̄ | 50 − 5 × 30 = −100 |

**Proof 1, the best b.** For a fixed a, let zᵢ = yᵢ − a × xᵢ. Residual: zᵢ − b = (zᵢ − z̄) + (z̄ − b). Square and add: S = Σ(zᵢ − z̄)² + 2 × (z̄ − b) × Σ(zᵢ − z̄) + n × (z̄ − b)². The middle term is zero, because Σ(zᵢ − z̄) = n × z̄ − n × z̄ = 0 (video 7). S is smallest when b = z̄ = ȳ − a × x̄: the line passes through the mean point.

**Proof 2, the best slope.** With this b, the residual is vᵢ − a × uᵢ, where uᵢ = xᵢ − x̄ and vᵢ = yᵢ − ȳ. Square, add and divide by n: S ÷ n = σᵧ² − 2 × a × cov(x, y) + a² × σₓ² (videos 9 and 13). Let k = cov(x, y) ÷ σₓ²; since a² − 2 × a × k = (a − k)² − k², we get S ÷ n = σₓ² × (a − k)² + σᵧ² − k² × σₓ², smallest when a = k.

**Proof 3, the slope from r.** r = cov(x, y) ÷ (σₓ × σᵧ), so cov(x, y) = r × σₓ × σᵧ, and a = r × σₓ × σᵧ ÷ (σₓ × σₓ) = r × σᵧ ÷ σₓ.

## 3. Interpreting and predicting

- **Slope**: average gap in y, along the line, when x increases by one unit. It is an association, not an effect.
- **Prediction**: ŷ = a × x + b. **Residual**: e = y − ŷ (positive if the point is above the line). The residuals add up to zero.
- **Extrapolating** means predicting outside the range of the data: avoid it. At 15 degrees, the line predicts −25 juices!

## Common mistakes

- Going from a high r to a cause: r(x, y) = r(y, x), it shows no direction.
- Taking r for the slope: r has no unit, a is in units of y per unit of x.
- Inverting the line to predict x: redo the computation, with slope cov(x, y) ÷ σᵧ².

## Exercises and answers

1. More mosquito nets handed out, more malaria: why? **Reverse causation: more nets go where malaria is high.**
2. Accidents with training: beginners 20/100, experienced 20/400; without: 80/400 and 5/100. Effect of the training? **8% against 17% overall, but 20% and 20%, 5% and 5% at equal experience: no visible effect.**
3. Distances 2, 4, 6, 8 km; times 11, 15, 21, 29 min? **ŷ = 3x + 4.**
4. x̄ = 40, σₓ = 10, ȳ = 200, σᵧ = 50, r = 0.6: prediction at 50? **a = 3, b = 80, ŷ = 230.**
5. A 5 km delivery took 22 min: residual? Predict 40 km? **+3 min; no, extrapolation.**
6. Slope 3 in ŷ = 3x + 80 (x: age)? **One more year goes with 3 thousand francs more on average.**
7. Exam style. Rain 2, 4, 6, 8, 10 cm; claims 15, 20, 30, 40, 45? **ŷ = 4x + 6; 34 claims at 7 cm; umbrellas are not the cause, rain is the common cause.**

Fictional data, made up for the lesson.
