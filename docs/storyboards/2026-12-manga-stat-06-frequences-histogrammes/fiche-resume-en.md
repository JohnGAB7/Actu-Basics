<!-- math -->
# Frequency tables, histograms and the shape of a distribution

Statistics path, video 6 · Prerequisites: Sessions S01 and S05: discrete and continuous variables, shares and percentages. Divisions and sums of decimal numbers. No programming knowledge: the code exercise starts with a user guide. Actu-Basics Insurance is a fictional company.

## 1. Counts and relative frequencies

Definitions. Take $n$ units and a variable whose values (or bins) are numbered $i = 1, \dots, k$. The count $n_i$ is the number of units taking value $i$ (or falling in bin $i$); $n_1 + \dots + n_k = n$. The relative frequency is $f_i = \frac{n_i}{n}$; frequencies lie between 0 and 1 and add up to 1. In plain words: the count says “how many”, the frequency says “what share”. To compare two portfolios of different sizes, compare frequencies.

$$f_i = \frac{n_i}{n}, \qquad \sum_{i=1}^{k} f_i = 1$$

Out of 50 policies, 30 with no claim, 12 with one, 6 with two, 2 with three: frequencies $0.6$; $0.24$; $0.12$; $0.04$, adding up to 1.

## 2. Cumulative frequencies

Definition. With values or bins sorted in increasing order, the cumulative frequency $F_i$ is the sum of the frequencies of value (or bin) $i$ and of all the previous ones: $F_i = f_1 + \dots + f_i$. It answers “what share of the units is at most at this value?” (or below the right bound of the bin). The last one is 1. The share above a threshold is obtained by complement: $1 - F_i$. In plain words: add as you go, like a counter.

$$F_i = \sum_{j=1}^{i} f_j, \qquad \text{share beyond} = 1 - F_i$$

Settlement times of the “By hand” step: $F = 0.3$; $0.7$; $0.9$; $1$. Share settled in 20 days or more: $1 - 0.7 = 0.3$.

## 3. Bar chart or histogram

Definitions. For a discrete variable with few values (a number of claims), draw a bar chart: one bar per value, separated from the others, with height equal to the count or the frequency. For a continuous variable (a time, an amount), group the values into adjacent bins $[a ; b[$: the bin contains $a$ but not $b$, so that each value falls into exactly one bin. Then draw a histogram: one bar per bin, touching its neighbours, because there is no gap between bins. In plain words: separate bars for isolated values, touching bars for a cut-up interval.

## 4. Unequal bins: the density

Definition. In a histogram, the area of a bar represents the frequency of the bin. Its height is therefore the density $d_i = \frac{f_i}{b_i - a_i}$, the frequency per unit of width. Reason: area $=$ height $\times$ width $= \frac{f_i}{b_i - a_i} \times (b_i - a_i) = f_i$, and the total area is 1. If all bins have the same width, heights are proportional to frequencies and frequencies can be plotted directly. If widths differ, using counts as heights inflates the wide bins. In plain words: a bin twice as wide holding the same share must be half as tall.

$$d_i = \frac{f_i}{b_i - a_i}, \qquad \text{area} = d_i \times (b_i - a_i) = f_i$$

Bin $[20 ; 40[$ with frequency $0.2$: height $0.2/20 = 0.01$. Bin $[40 ; 80[$ with frequency $0.1$: height $0.1/40 = 0.0025$, four times lower.

## 5. Shape of a distribution and median by interpolation

Vocabulary. The mode is the densest bin (the peak). A distribution is symmetric if its two sides look alike around the peak; right-skewed if it has a long tail towards large values (common for claim amounts and times); left-skewed in the opposite case; bimodal if it has two peaks, a possible sign of two groups mixed together. The median is the value that leaves 50% of the units below it. With grouped data, locate it in the bin where the cumulative frequency crosses 0.5, then estimate it by assuming the values are spread evenly within that bin (linear interpolation). The same method gives any quantile $q$ (for example 0.9). In plain words: move into the bin in proportion to what is missing to reach $q$.

$$x_q = a_i + \frac{q - F_{i-1}}{f_i} \times (b_i - a_i)$$

“By hand” step, $q = 0.5$: the cumulative frequency goes from $0.3$ to $0.7$ within $[10 ; 20[$, so $x_{0.5} = 10 + \frac{0.5 - 0.3}{0.4} \times 10 = 10 + 5 = 15$ days.

## Worked example: Example 1 · The number of claims of 50 policies

Actu-Basics Insurance, a fictitious company, counts the claims of 50 policies: 30 have 0, 12 have 1, 6 have 2 and 2 have 3. Build the table of frequencies and cumulative frequencies, then give the share of policies with at least one claim.

1. Discrete variable: one row per value, bar chart with separate bars.
2. Frequencies: $30/50 = 0.6$; $12/50 = 0.24$; $6/50 = 0.12$; $2/50 = 0.04$.
3. Cumulative: $0.6$; $0.84$; $0.96$; $1$.
4. At least one claim: $1 - F_0 = 1 - 0.6 = 0.4$.

**Frequencies $0.6$; $0.24$; $0.12$; $0.04$; 40% of the policies have at least one claim.** The distribution is right-skewed: many zeros, a few policies with several claims.

## Common mistakes

- Counting twice a value equal to a bound.
- Using counts as heights with unequal bins.
- Leaving spaces between the bars.
- Interpolating in the wrong bin.
- Forgetting to multiply by the bin width.

## Exercises and answers

1. *Basic.* Out of 40 drivers, 22 had no claim, 10 had 1, 6 had 2 and 2 had 3. Give the frequencies, the cumulative frequencies and the share of drivers with at least one claim. **Answer:** Frequencies: $22/40 = 0.55$; $10/40 = 0.25$; $6/40 = 0.15$; $2/40 = 0.05$. Cumulative: $0.55$; $0.8$; $0.95$; $1$. At least one claim: $1 - 0.55 = 0.45$.

2. *Basic.* Choose between a bar chart and a histogram: a) number of children per policyholder; b) claim amount in euros; c) exact age of policyholders; d) number of policies per client. **Answer:** a) Bar chart: discrete variable with few values. b) Histogram: continuous variable. c) Histogram: continuous variable, grouped into age bins. d) Bar chart: discrete variable.

3. *Intermediate.* Twelve claim amounts, in hundreds of euros: 1; 3; 4; 4.9; 5; 6; 7; 9.9; 10; 12; 15; 19. Put them into the bins $[0 ; 5[$, $[5 ; 10[$ and $[10 ; 20[$, then compute frequencies and heights. **Answer:** $[0 ; 5[$: 1; 3; 4; 4.9, that is 4. $[5 ; 10[$: 5; 6; 7; 9.9, that is 4. $[10 ; 20[$: 10; 12; 15; 19, that is 4. Frequencies: $4/12 = 1/3$ each. Heights: $\frac{1/3}{5} \approx 0.067$; $\approx 0.067$; $\frac{1/3}{10} \approx 0.033$.

4. *Intermediate.* 400 policyholders: 70 in $[18 ; 25[$, 200 in $[25 ; 45[$, 130 in $[45 ; 75[$. Compute the frequencies and the histogram heights. What wrong conclusion would counts as heights suggest? **Answer:** Frequencies: $70/400 = 0.175$; $0.5$; $0.325$. Widths: 7; 20; 30. Heights: $0.175/7 = 0.025$; $0.5/20 = 0.025$; $0.325/30 \approx 0.0108$. With counts, the bin $[25 ; 45[$ would look nearly three times as dense as $[18 ; 25[$ ($200$ against $70$), whereas their densities are equal.

5. *Advanced.* The claim amounts of a portfolio have cumulative frequencies: $0.45$ at €1,000, $0.75$ at €2,000, $0.95$ at €5,000 and $1$ at €10,000 (bins $[0 ; 1{,}000[$, $[1{,}000 ; 2{,}000[$, $[2{,}000 ; 5{,}000[$, $[5{,}000 ; 10{,}000[$). a) Recover the frequencies. b) Estimate the median. c) Estimate the 90% quantile. d) Describe the shape. **Answer:** a) Frequencies: $0.45$; $0.75 - 0.45 = 0.30$; $0.95 - 0.75 = 0.20$; $1 - 0.95 = 0.05$. b) The cumulative frequency crosses 0.5 in $[1{,}000 ; 2{,}000[$: $x_{0.5} = 1{,}000 + \frac{0.5 - 0.45}{0.30} \times 1{,}000 \approx \text{€}1{,}166.67$. c) The cumulative frequency crosses 0.9 in $[2{,}000 ; 5{,}000[$: $x_{0.9} = 2{,}000 + \frac{0.9 - 0.75}{0.20} \times 3{,}000 = 2{,}000 + 2{,}250 = \text{€}4{,}250$. d) Heights: $0.00045$; $0.0003$; $\approx 0.0000667$; $0.00001$ per euro: decreasing, long tail up to €10,000, right-skewed distribution.

## Key points

- Frequency $f_i = n_i/n$; sum 1. Cumulative $F_i = f_1 + \dots + f_i$; share beyond $= 1 - F_i$.
- Discrete variable: separate bars; continuous: histogram with touching bins $[a ; b[$.
- Histogram height: density $f_i/(b_i - a_i)$; the area is the frequency.
- Shape: peak, symmetry, skew on the side of the long tail, two peaks.
- Grouped quantile: $x_q = a_i + \frac{q - F_{i-1}}{f_i} \times (b_i - a_i)$.
