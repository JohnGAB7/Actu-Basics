<!-- math -->
# Percentages, charts and first probabilities: reading a number correctly

Statistics path, video 5 · Prerequisites: Sessions S01 to S03: rates, frequency, shares. Multiplying and dividing decimal numbers; square root (end of high school level). No programming knowledge: the code exercise starts with a user guide. Actu-Basics Insurance is a fictional company.

## 1. Percent change and growth factor

Definitions. When a quantity goes from $V_0$ (starting value) to $V_1$ (end value), its absolute change is $V_1 - V_0$ and its percent change is $t = \frac{V_1 - V_0}{V_0}$, often expressed as a percentage. The growth factor is $1 + t = \frac{V_1}{V_0}$: the number by which $V_0$ is multiplied to obtain $V_1$. A 20% increase corresponds to the factor $1.2$; a 10% decrease, to the factor $0.9$. In plain words: always divide by the starting value; the growth factor is handier than the percentage as soon as there are several steps.

$$t = \frac{V_1 - V_0}{V_0}, \qquad V_1 = V_0 \times (1 + t)$$

A €500 premium that goes to €600: $t = \frac{100}{500} = 0.2$, that is +20%, and $600 = 500 \times 1.2$.

## 2. Chained changes, reverse change and average rate

Property. After several successive changes $t_1, t_2, \dots, t_k$, the final value is $V_0 \times (1 + t_1) \times (1 + t_2) \times \dots \times (1 + t_k)$: growth factors multiply, percentages do not add up. Reason: the second change applies to the value already modified, not to $V_0$. The reverse change, which brings back the starting value, has factor $\frac{1}{1 + t}$: after −20% (factor $0.8$), you need $\frac{1}{0.8} = 1.25$, that is +25%. The average rate over $n$ periods is the constant rate $t_m$ that gives the same overall change: $(1 + t_m)^n = 1 + t_{\text{overall}}$, so $1 + t_m = (1 + t_{\text{overall}})^{1/n}$, the $n$-th root, that is the number which, multiplied $n$ times by itself, gives back $1 + t_{\text{overall}}$. For $n = 2$, it is the square root. In plain words: multiply the growth factors, never add the percentages.

$$1 + t_{\text{overall}} = (1 + t_1) \times (1 + t_2) \times \dots \times (1 + t_k)$$

+20% then −10%: $1.2 \times 0.9 = 1.08$, that is +8%, not +10%. +10% then −10%: $1.1 \times 0.9 = 0.99$, that is −1%.

$$1 + t_m = \sqrt{1 + t_{\text{overall}}} \quad (n = 2)$$

+21% in two years: $\sqrt{1.21} = 1.1$, that is 10% a year, not $21/2 = 10.5$%.

## 3. Percentage points or percent

Definition. When the quantity studied is itself a rate (claim rate, unemployment rate, interest rate), the difference between two rates is expressed in percentage points. A rate that goes from 4% to 5% gains 1 point; its percent change is $\frac{5 - 4}{4} = 25$%. Both sentences “+1 point” and “+25%” are correct; the sentence “+1%” is wrong. In plain words: points measure the gap, percent measures the gap relative to the start.

## 4. Rate per 1,000

Definition. To compare groups of different sizes, the number of events is divided by the number exposed: $\text{rate} = 1{,}000 \times \frac{\text{events}}{\text{exposed}}$, read “per 1,000” and written ‰. We use 1,000 (or 100,000) to avoid tiny numbers. In plain words: a group with more events is not necessarily riskier; it may just be bigger. In session S01, the claim frequency already divided claims by an exposure: the rate per 1,000 is the same idea.

$$\text{rate per 1 000} = 1{,}000 \times \frac{\text{events}}{\text{exposed}}$$

30 thefts out of 10,000 bikes: $1{,}000 \times 30 / 10{,}000 = 3$ ‰. 9 thefts out of 1,500 bikes: $6$ ‰. The small group has fewer thefts but twice the risk.

## 5. Misleading charts

Definitions. A truncated vertical axis does not start at 0. On a bar chart, it magnifies gaps: with an axis starting at $a$, two bars of heights $b$ and $c$ look in the ratio $\frac{c - a}{b - a}$ instead of $\frac{c}{b}$. An image or icon enlarged by a factor $k$ in height and width has its area multiplied by $k^2$: the eye perceives the area, not the height. In plain words: on a bar chart, the axis must start at 0; a line chart may have a truncated axis if clearly stated, because it shows changes, not ratios of heights.

$$\text{perceived ratio} = \frac{c - a}{b - a}, \qquad \text{true ratio} = \frac{c}{b}$$

Bars of 96 and 98 on an axis starting at 95: $\frac{3}{1} = 3$ perceived, for $\frac{98}{96} \approx 1.02$ true.

## Worked example: Example 1 · A claim rate going from 4% to 5%

The claim rate of a portfolio of Actu-Basics Insurance, a fictitious company, goes from 4% to 5%. Describe this change in points and in percent, and correct the sentence “the rate rose by 1%”.

1. Gap: $5 - 4 = 1$ percentage point.
2. Percent change: $\frac{5 - 4}{4} = \frac{1}{4} = 0.25$, that is +25%.
3. “+1%” would mean going from 4% to $4 \times 1.01 = 4.04$%.

**+1 point, that is +25%.** The risk rose by a quarter: saying “+1%” understates it twenty-five times.

## Common mistakes

- Dividing by the end value.
- Saying “+1%” for +1 point.
- Adding the percentages.
- Dividing the overall rate by the number of periods to get the average rate.
- Comparing 30 thefts with 9 thefts without looking at group sizes.
- Judging a gap by eye on a truncated axis.

## Exercises and answers

1. *Basic.* A region's unemployment rate goes from 8% to 6%. Give the change in points and in percent, and say which sentences are correct: a) “unemployment fell by 2%”; b) “unemployment fell by 2 points”; c) “unemployment fell by 25%”. **Answer:** Gap: $6 - 8 = -2$ points. Percent change: $\frac{6 - 8}{8} = -0.25$, that is −25%. a) Wrong. b) Correct. c) Correct.

2. *Basic.* Compute the overall change: a) +10% then +10%; b) −20% then +20%; c) +5% three years in a row. **Answer:** a) $1.1 \times 1.1 = 1.21$: +21%. b) $0.8 \times 1.2 = 0.96$: −4%. c) $1.05 \times 1.05 \times 1.05 = 1.157625$: about +15.8%.

3. *Intermediate.* A €400 premium falls by 20% during a promotion. a) What is the promotional premium? b) By what percentage must it be raised to get back to €400? c) Check. **Answer:** a) $400 \times 0.8 = \text{€}320$. b) Reverse factor: $\frac{1}{0.8} = 1.25$, that is +25%. c) $320 \times 1.25 = \text{€}400$.

4. *Intermediate.* Branch A has 45 claims for 9,000 policies, branch B 18 claims for 2,400 policies. Which has more claims? Which has the higher rate? Give the gap between the rates in points per 1,000 and in percent. **Answer:** A has more claims: 45 against 18. Rate of A: $1{,}000 \times 45/9{,}000 = 5$ ‰. Rate of B: $1{,}000 \times 18/2{,}400 = 7.5$ ‰. Gap: $7.5 - 5 = 2.5$ points per 1,000, that is $\frac{2.5}{5} = 50$% more for B.

5. *Advanced.* The average cost of a claim goes from €2,000 to €2,420 in two years. a) What is the overall change? b) What is the average annual rate? c) An analyst announces “10.5% a year”: where does the mistake come from? d) On a bar chart whose axis starts at €1,900, how many times taller does the €2,420 bar look than the €2,000 bar? **Answer:** a) $\frac{2{,}420}{2{,}000} = 1.21$: +21%. b) $1 + t_m = \sqrt{1.21} = 1.1$: 10% a year. Check: $2{,}000 \times 1.1 = 2{,}200$, then $2{,}200 \times 1.1 = 2{,}420$. c) The analyst divided 21% by 2, as if increases added up. With 10.5% a year: $2{,}000 \times 1.105^2 \approx \text{€}2{,}442$, too high. d) Visible parts: $2{,}420 - 1{,}900 = 520$ and $2{,}000 - 1{,}900 = 100$, perceived ratio $5.2$ for a true ratio of $1.21$.

## Key points

- Percent change: $t = (V_1 - V_0)/V_0$; growth factor $1 + t$.
- Successive changes: multiply the growth factors, never add the percentages.
- Reverse: $1/(1 + t)$; average rate over $n$ periods: $n$-th root of the overall growth factor.
- Gap between two rates: in points; change of a rate: in percent.
- Comparing groups: rate per 1,000; bar chart: axis at 0.
