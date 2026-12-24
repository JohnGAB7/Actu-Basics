# Survey sampling: stratified, cluster and weights

Statistics path, video 35 · Skill S6.04 · Prerequisites: videos 2, 9 and 33

**Notation.** N: population size; n: sample size; μ and σ: population mean and standard deviation; W(h) = N(h) ÷ N: share of stratum h. Draws with replacement, or n small compared with N.

## 1. Sampling design and stratification

**Definitions.** A **sampling design** is the rule, written in advance, that gives each possible sample its probability of being drawn. The **inclusion probability** π(i) is the probability that individual i is in the sample; it must be strictly positive for everyone. Simple random sampling: π(i) = n ÷ N and Var(x̄) = σ² ÷ n.

**Stratified sampling.** Split the population into strata and take an independent simple random draw in **every** stratum. Unbiased estimator: x̄(st) = Σ W(h) × x̄(h).

| Design | Draws in stratum h | Variance of the mean | City (n = 200) |
|---|---|---|---|
| Simple random | by chance | σ² ÷ n | 169 ÷ 200 = 0.845 |
| Proportional | n × W(h) | (1 ÷ n) × Σ W(h) × σ(h)² | 85 ÷ 200 = 0.425 |
| Neyman | n × W(h) × σ(h) ÷ Σ W(k) × σ(k) | (1 ÷ n) × (Σ W(h) × σ(h))² | 64 ÷ 200 = 0.32 |

**Why it helps.** σ² = Σ W(h) × σ(h)² + Σ W(h) × (μ(h) − μ)²: variance **within** the strata, plus variance **between** the strata. The proportional design removes the second one (here 169 = 85 + 84).

**Neyman is optimal.** For every t, Σ (a(h) − t × b(h))² ≥ 0; with t = P ÷ B, this gives P² ≤ A × B (Cauchy-Schwarz; A, B: sums of squares, P: sum of products). Take a(h) = W(h) × σ(h) ÷ √n(h) and b(h) = √n(h): (Σ W(h) × σ(h))² ≤ Var(x̄(st)) × n, with equality if n(h) is proportional to W(h) × σ(h).

## 2. Clusters

**Definition.** Draw m clusters out of M and interview everyone in them: π(i) = m ÷ M. **Two stages**: then draw b individuals out of the B in each cluster: π(i) = (m ÷ M) × (b ÷ B).

**Design effect** (clusters of equal size b, ρ = correlation between two individuals of the same cluster): deff = 1 + (b − 1) × ρ; Var(x̄) = (σ² ÷ n) × deff; effective size = n ÷ deff.

**Proof.** Sum over a cluster: b × σ² + b × (b − 1) × ρ × σ². Divide by b² for the cluster mean, then by m for the mean of m independent clusters; since n = m × b, what remains is (σ² ÷ n) × [1 + (b − 1) × ρ].

**Example.** m = 10, b = 20, ρ = 0.05: deff = 1.95; standard error ≈ 1.28 instead of 0.92; 200 answers are worth about 103.

| | Strata | Clusters |
|---|---|---|
| We draw | in all of them | only some |
| Goal | precision | cost, or no available list |
| Good group | similar people | varied people |

## 3. Weights

**Definition.** Sampling weight: d(i) = 1 ÷ π(i), the number of individuals each answer stands for. Estimated total (Horvitz-Thompson): T̂ = Σ d(i) × x(i). Weighted mean: Σ d(i) × x(i) ÷ Σ d(i).

**Proof.** I(i) = 1 if i is drawn, 0 otherwise: E(I(i)) = π(i). So E(T̂) = Σ π(i) × x(i) ÷ π(i) = Σ x(i) = T, for any design where every π(i) is positive.

**Example.** Neyman sample (75, 75, 50), means 20, 30, 50: raw mean 31.25. Weights 80, 40, 20: 260,000 ÷ 10,000 = 26.

## Common mistakes

- Taking quotas filled with passers-by for stratified sampling: the inclusion probability is unknown.
- Using σ ÷ √n with clusters: multiply by √deff.
- Weighting the top but dividing by n: divide by the sum of the weights.

## Exercises and answers

1. School of 500, 300 and 200 students, n = 50, proportional design? **25, 15 and 10.**
2. W = 0.75 and 0.25, standard deviations 4 and 12, n = 60? **Proportional: 48 ÷ 60 = 0.8. Neyman: 30 and 30, variance 36 ÷ 60 = 0.6.**
3. Name the design: 8 whole classes; 30 policyholders per region; 500 numbers from the list; 12 villages then 15 homes? **Cluster; stratified; simple random; two-stage.**
4. 30 classes of 25 students, ρ = 0.10? **deff = 3.4; effective size 750 ÷ 3.4 ≈ 221.**
5. Probabilities 0.01, 0.01, 0.005, 0.002 and values 10, 20, 30, 50? **Weights 100, 100, 200, 500; total 34,000; mean 34,000 ÷ 900 ≈ 37.8.**
6. What does a weight of 250 mean? **The person had a 1 ÷ 250 = 0.4% chance of being drawn.**
7. Exam style. 8,000 personal and 2,000 business policies, 100 drawn from each; means 50 and 200, standard deviations 30 and 120? **Weights 80 and 20; mean 80; total 800,000; variance 5.76 + 5.76 = 11.52; standard error ≈ 3.39; 95% margin ≈ 6.65.**

Data made up for the lesson, spending in thousands of CFA francs.
