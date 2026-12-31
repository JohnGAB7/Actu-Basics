<!-- math -->
# Calculation tools 1: fractions, proportions, powers of 10 and Σ notation

Statistics path, video 4 · Prerequisites: The four operations on whole numbers and decimals. Nothing else: this session opens the Mathematics path. No programming knowledge: the coding exercise starts with a user guide. Actu-Basics Insurance is a fictional company.

## 1. Fractions

Definition. For $b \neq 0$, $\frac{a}{b}$ is the number which, multiplied by $b$, gives $a$; $a$ is the numerator, $b$ the denominator. Property: multiplying or dividing $a$ and $b$ by the same non-zero number does not change the fraction. Simplifying means dividing by the greatest common divisor; the fraction is then in lowest terms. Operations: to add, use a common denominator, $\frac{a}{b} + \frac{c}{d} = \frac{a \times d + c \times b}{b \times d}$; to multiply, multiply numerators and denominators; to divide by $\frac{c}{d}$ (with $c \neq 0$), multiply by its reciprocal $\frac{d}{c}$. In plain words: a fraction is a division not yet carried out.

$$\frac{a}{b} + \frac{c}{d} = \frac{a \times d + c \times b}{b \times d}, \qquad \frac{a}{b} \times \frac{c}{d} = \frac{a \times c}{b \times d}, \qquad \frac{a/b}{c/d} = \frac{a}{b} \times \frac{d}{c}$$

$\frac{12}{18} = \frac{2}{3}$; $\frac{1}{4} + \frac{1}{6} = \frac{6 + 4}{24} = \frac{10}{24} = \frac{5}{12}$; $\frac{2}{3} \times \frac{9}{4} = \frac{18}{12} = \frac{3}{2}$.

## 2. Proportionality and the rule of three

Definition. Two quantities $x$ and $y$ are proportional if there is a number $k$, the constant of proportionality, such that $y = k \times x$ for all values. Then $\frac{y}{x} = k$ is constant: it is the value for one unit. Rule of three: if $x$ matches $y$, then $x'$ matches $y' = y \times \frac{x'}{x}$. Reason: $y' = k \times x'$ with $k = \frac{y}{x}$. Before applying it, check that the situation is proportional: costs with a fixed part ($y = 100 + 30 \times x$) are not. In plain words: go through the value for one, then multiply.

$$y' = y \times \frac{x'}{x} = \frac{y}{x} \times x'$$

5 policies cost €240: $240/5 = \text{€}48$ per policy, so 8 policies cost $48 \times 8 = \text{€}384$.

## 3. Powers of 10 and scientific notation

Definitions. For a whole number $n \geq 1$, $10^n$ is the product of $n$ factors 10, $10^0 = 1$ and $10^{-n} = \frac{1}{10^n}$. Rules, for whole numbers $a$ and $b$: $10^a \times 10^b = 10^{a+b}$ (count the factors 10), $\frac{10^a}{10^b} = 10^{a-b}$, $(10^a)^b = 10^{a \times b}$. The scientific notation of a positive number is $m \times 10^k$, with $1 \le m < 10$ and $k$ a whole number; the exponent $k$ gives the order of magnitude. To multiply two numbers written this way, multiply the $m$ and add the exponents, then bring $m$ back between 1 and 10. In plain words: the exponent counts how many places the decimal point moves.

$$10^a \times 10^b = 10^{a+b}, \qquad \frac{10^a}{10^b} = 10^{a-b}, \qquad (10^a)^b = 10^{a \times b}$$

$45{,}000 = 4.5 \times 10^4$; $0.003 = 3 \times 10^{-3}$; $(4.5 \times 10^4) \times (2 \times 10^{-3}) = 9 \times 10^1 = 90$.

## 4. Σ notation and its linearity

Definition. $\sum_{i=1}^{n} x_i$ reads "the sum of the $x_i$ for $i$ from 1 to $n$" and equals $x_1 + x_2 + \dots + x_n$; $i$ is the index, a dummy variable (you can call it $j$ without changing anything). Properties (linearity), checked by writing out the terms: $\sum (x_i + y_i) = \sum x_i + \sum y_i$; $\sum a \times x_i = a \times \sum x_i$ (factor $a$ out); $\sum_{i=1}^{n} b = n \times b$ (the constant is added $n$ times). Traps: $\sum x_i^2 \neq (\sum x_i)^2$ and $\sum x_i \times y_i \neq \sum x_i \times \sum y_i$. Use: the mean is written $\bar{x} = \frac{1}{n} \times \sum x_i$. In plain words: Σ is a loop of additions, and constants come out of it.

$$\sum_{i=1}^{n} (a \times x_i + b) = a \times \sum_{i=1}^{n} x_i + n \times b$$

"By hand" step: $\sum x_i = 16$, so $\sum (2x_i - 1) = 2 \times 16 - 4 \times 1 = 28$; but $\sum x_i^2 = 74 \neq 16^2 = 256$.

## 5. The sum of the first whole numbers

Property. $\sum_{i=1}^{n} i = 1 + 2 + \dots + n = \frac{n(n+1)}{2}$. Proof (credited to Gauss): write $S = 1 + 2 + \dots + n$, then the same sum backwards, $S = n + (n - 1) + \dots + 1$. Adding term by term, each column is worth $n + 1$, and there are $n$ columns: $2S = n \times (n+1)$, so $S = \frac{n(n+1)}{2}$. Consequence with linearity: the sum of terms that grow by the same amount (an arithmetic progression) is computed without adding everything up. In plain words: pair the first with the last, the second with the second-to-last…

$$\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$$

$n = 100$: $\frac{100 \times 101}{2} = 5{,}050$. With linearity: $\sum_{i=1}^{10} (3i + 2) = 3 \times 55 + 10 \times 2 = 185$.

## Worked example: Example 1 · A frequency and its fraction

An office of Actu-Basics Insurance, a fictitious company, has 18 claims for 240 policies. Write the frequency in lowest terms, then as a decimal and a percentage.

1. Greatest common divisor of 18 and 240: 6.
2. $\frac{18}{240} = \frac{3}{40}$.
3. $\frac{3}{40} = 0.075$, that is $7.5$%.

**$\frac{3}{40} = 0.075 = 7.5$%.** About 7 to 8 claims per 100 policies.

## Common mistakes

- Adding numerators and denominators: $\frac{1}{4} + \frac{1}{6} \neq \frac{2}{10}$.
- Inverting the ratio ($y \times x / x'$).
- Writing $\sum b = b$ instead of $n \times b$.

## Exercises and answers

1. *Basic.* Simplify $\frac{45}{60}$, then compute $\frac{1}{3} + \frac{1}{4}$ and $\frac{3}{5} \div \frac{9}{10}$. **Answer:** $\frac{45}{60} = \frac{3}{4}$ (divide by 15). $\frac{1}{3} + \frac{1}{4} = \frac{4 + 3}{12} = \frac{7}{12}$. $\frac{3}{5} \times \frac{10}{9} = \frac{30}{45} = \frac{2}{3}$.

2. *Basic.* a) 3 kg of fruit cost €7.50: price of 5 kg? b) A subscription costs €20 plus €2 per hour. 10 hours cost €40; do 20 hours cost €80? **Answer:** a) $7.50/3 = \text{€}2.50$ per kilo; $2.50 \times 5 = \text{€}12.50$. b) No: $20 + 2 \times 20 = \text{€}60$. The fixed part of €20 makes the situation non-proportional.

3. *Intermediate.* Compute $\frac{10^3 \times 10^{-7}}{10^{-2}}$, then write $0.00052$ and $3{,}800{,}000$ in scientific notation, and compute their product. **Answer:** $10^{3 - 7 - (-2)} = 10^{-2}$. $0.00052 = 5.2 \times 10^{-4}$; $3{,}800{,}000 = 3.8 \times 10^6$. Product: $5.2 \times 3.8 = 19.76$, so $19.76 \times 10^2 = 1.976 \times 10^3 = 1{,}976$.

4. *Intermediate.* Compute $\sum_{i=1}^{20} i$, then $\sum_{i=1}^{20} (4i - 3)$ and $\sum_{i=11}^{20} i$. **Answer:** $\sum_{i=1}^{20} i = \frac{20 \times 21}{2} = 210$. $\sum (4i - 3) = 4 \times 210 - 20 \times 3 = 840 - 60 = 780$. $\sum_{i=11}^{20} i = 210 - \sum_{i=1}^{10} i = 210 - 55 = 155$.

5. *Advanced.* Actu-Basics Insurance, a fictitious company, has 50 policies numbered 1 to 50. Policy $i$ has a premium of $200 + 4 \times i$ euros. a) Write the total premium with Σ. b) Compute it. c) Compute the average premium. **Answer:** a) $\sum_{i=1}^{50} (200 + 4 \times i)$. b) Linearity: $50 \times 200 + 4 \times \sum_{i=1}^{50} i = 10{,}000 + 4 \times 1{,}275 = 10{,}000 + 5{,}100 = \text{€}15{,}100$. c) $\frac{15{,}100}{50} = \text{€}302$.

## Key points

- Fractions: sum over a common denominator, product term by term, quotient by the reciprocal.
- Rule of three: $y' = \frac{y}{x} \times x'$, only if proportional.
- $10^a \times 10^b = 10^{a+b}$; scientific notation $m \times 10^k$, $1 \le m < 10$.
- $\sum (a \times x_i + b) = a \times \sum x_i + n \times b$; $\sum x_i^2 \neq (\sum x_i)^2$.
- $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$.
