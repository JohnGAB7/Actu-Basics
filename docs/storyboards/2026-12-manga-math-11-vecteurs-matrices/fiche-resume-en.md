<!-- math -->
# Vectors, matrices and matrix multiplication

Mathematics path, video 11 · Prerequisites: Σ notation (module S04). Solving a first-degree equation, such as $3 \times x + 2 = 11$. No programming knowledge: the coding exercise starts with a user guide. Actu-Basics Insurance is a fictional company.

## 1. Matrices and vectors

Definitions. An $n \times m$ matrix is a table of numbers with $n$ rows and $m$ columns; $a_{ij}$ is the entry in row $i$ and column $j$. A matrix with a single column is a column vector, with a single row a row vector. A square matrix has as many rows as columns; the identity matrix $I$ has 1s on the diagonal and 0s elsewhere. Entry-by-entry operations: the sum $A + B$ of two matrices of the same size adds the entries in the same place, and $k \times A$ multiplies each entry by the number $k$. Example: for $A = \begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}$, $a_{21} = 2$ and $2 \times A = \begin{pmatrix} 6 & 2 \\ 4 & 8 \end{pmatrix}$. In plain words: a matrix is an Excel table, and its simple operations are done cell by cell.

$$A = \begin{pmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{pmatrix} \qquad I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$$

The first index gives the row, the second the column.

## 2. The matrix product

Definition. If $A$ is $n \times m$ and $B$ is $m \times p$, the product $A \times B$ is the $n \times p$ matrix with entries $(A \times B)_{ij} = \sum_{k=1}^{m} a_{ik} \times b_{kj}$: row $i$ of $A$ and column $j$ of $B$ are multiplied term by term, then added. It only exists if the number of columns of $A$ equals the number of rows of $B$. Why this definition? Because it writes a linear system: $\begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix} \times \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 3 \times x + 1 \times y \\ 2 \times x + 4 \times y \end{pmatrix}$, and chaining two linear transformations amounts to multiplying their matrices. Properties: $A \times I = I \times A = A$; in general $A \times B \neq B \times A$ (order matters). Example: $A \times A = \begin{pmatrix} 3 \times 3 + 1 \times 2 & 3 \times 1 + 1 \times 4 \\ 2 \times 3 + 4 \times 2 & 2 \times 1 + 4 \times 4 \end{pmatrix} = \begin{pmatrix} 11 & 7 \\ 14 & 18 \end{pmatrix}$.

$$(A \times B)_{ij} = \sum_{k=1}^{m} a_{ik} \times b_{kj}$$

Size: $(n \times m)$ times $(m \times p)$ gives $n \times p$; the two $m$ in the middle must be equal.

## 3. The 2 × 2 determinant

Definition. For $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $\det A = a \times d - b \times c$. Interpretation: $|\det A|$ is the area of the parallelogram formed by the two columns of $A$, that is, the factor by which $A$ multiplies areas. Property: $\det A = 0$ exactly when the two rows (or the two columns) are proportional; the parallelogram is then flat, and $A$ squashes the plane onto a line. Examples: $\det \begin{pmatrix} 2 & 5 \\ 1 & 3 \end{pmatrix} = 6 - 5 = 1$; $\det \begin{pmatrix} 2 & 4 \\ 1 & 2 \end{pmatrix} = 4 - 4 = 0$, and indeed the first row is twice the second. In plain words: the determinant tells whether the matrix keeps some “room” or squashes everything.

$$\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = a \times d - b \times c$$

Main diagonal minus the other diagonal, in that order.

## 4. The inverse of a 2 × 2 matrix

Definition. The inverse of $A$, if it exists, is the matrix $A^{-1}$ such that $A \times A^{-1} = A^{-1} \times A = I$. Property: if $\det A \neq 0$, $A^{-1} = \frac{1}{a \times d - b \times c} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$. Proof by the product: $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} = \begin{pmatrix} a \times d - b \times c & -a \times b + b \times a \\ c \times d - d \times c & -c \times b + d \times a \end{pmatrix} = (a \times d - b \times c) \times I$; dividing by $\det A$ gives $I$. If $\det A = 0$, no inverse exists: the product above is the zero matrix, and you cannot divide. Example: $\begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}^{-1} = \frac{1}{10} \times \begin{pmatrix} 4 & -1 \\ -2 & 3 \end{pmatrix}$. In plain words: swap the two diagonal entries, change the sign of the other two, and divide by the determinant.

$$A^{-1} = \frac{1}{a \times d - b \times c} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

Mandatory check: $A \times A^{-1}$ must give $I$ back.

## 5. 2 × 2 systems and Cramer's rule

The system $a \times x + b \times y = e$, $c \times x + d \times y = f$ is written $A \times v = w$ with $v = \begin{pmatrix} x \\ y \end{pmatrix}$ and $w = \begin{pmatrix} e \\ f \end{pmatrix}$ (section 2). If $\det A \neq 0$, multiply on the left by $A^{-1}$: $A^{-1} \times A \times v = I \times v = v$, so the unique solution is $v = A^{-1} \times w$. Carrying out this product with the formula of section 4: $x = \frac{d \times e - b \times f}{a \times d - b \times c}$ and $y = \frac{a \times f - c \times e}{a \times d - b \times c}$; this is Cramer's rule. If $\det A = 0$, the two equations have proportional left-hand sides: either they contradict each other (no solution), or they say the same thing (infinitely many). Example: $3 \times x + y = 7$ and $2 \times x + 4 \times y = 18$ give $x = \frac{28 - 18}{10} = 1$ and $y = \frac{54 - 14}{10} = 4$.

$$x = \frac{d \times e - b \times f}{a \times d - b \times c} \qquad y = \frac{a \times f - c \times e}{a \times d - b \times c}$$

Replace the column of the unknown with the right-hand side, and divide by $\det A$.

## Worked example: Example 1 · Order matters

For $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ and $B = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$, compute $A \times B$ and $B \times A$.

1. $A \times B = \begin{pmatrix} 1 \times 2 + 2 \times 1 & 1 \times 0 + 2 \times 3 \\ 0 \times 2 + 1 \times 1 & 0 \times 0 + 1 \times 3 \end{pmatrix} = \begin{pmatrix} 4 & 6 \\ 1 & 3 \end{pmatrix}$.
2. $B \times A = \begin{pmatrix} 2 \times 1 + 0 \times 0 & 2 \times 2 + 0 \times 1 \\ 1 \times 1 + 3 \times 0 & 1 \times 2 + 3 \times 1 \end{pmatrix} = \begin{pmatrix} 2 & 4 \\ 1 & 5 \end{pmatrix}$.
3. The two products are different.

**$A \times B \neq B \times A$.** Doing $B$ then $A$ is not doing $A$ then $B$, as with two successive discounts of different kinds.

## Common mistakes

- Multiplying cell by cell instead of row by column; assuming $A \times B = B \times A$.
- Forgetting a sign change or the division by the determinant.
- Mixing up the order of the unknowns between the two rows.

## Exercises and answers

1. *Basic.* Compute $\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{pmatrix} \times \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}$. Can the product be done in the other order? **Answer:** Sizes: $(2 \times 3)$ times $(3 \times 1)$ gives $2 \times 1$. $\begin{pmatrix} 1 + 0 + 6 \\ 4 + 0 + 12 \end{pmatrix} = \begin{pmatrix} 7 \\ 16 \end{pmatrix}$. In the other order, $(3 \times 1)$ times $(2 \times 3)$: 1 column against 2 rows, the product does not exist.

2. *Basic.* Compute the determinants of $\begin{pmatrix} 4 & 2 \\ 6 & 3 \end{pmatrix}$, $\begin{pmatrix} 5 & -2 \\ 3 & 1 \end{pmatrix}$ and $\begin{pmatrix} 0.5 & 0 \\ 0 & 4 \end{pmatrix}$. **Answer:** $4 \times 3 - 2 \times 6 = 12 - 12 = 0$: the second row is 1.5 times the first. $5 \times 1 - (-2) \times 3 = 5 + 6 = 11$. $0.5 \times 4 - 0 \times 0 = 2$.

3. *Intermediate.* Compute the inverse of $\begin{pmatrix} 4 & 7 \\ 2 & 6 \end{pmatrix}$ and check the first cell of the product. **Answer:** $\det = 24 - 14 = 10$. $A^{-1} = \frac{1}{10} \times \begin{pmatrix} 6 & -7 \\ -2 & 4 \end{pmatrix} = \begin{pmatrix} 0.6 & -0.7 \\ -0.2 & 0.4 \end{pmatrix}$. First cell of $A \times A^{-1}$: $4 \times 0.6 + 7 \times (-0.2) = 2.4 - 1.4 = 1$.

4. *Intermediate.* Solve $x + 2 \times y = 8$ and $3 \times x - y = 3$. **Answer:** $A = \begin{pmatrix} 1 & 2 \\ 3 & -1 \end{pmatrix}$, $\det A = -1 - 6 = -7$. $x = \frac{(-1) \times 8 - 2 \times 3}{-7} = \frac{-14}{-7} = 2$; $y = \frac{1 \times 3 - 3 \times 8}{-7} = \frac{-21}{-7} = 3$. Check: $2 + 6 = 8$ and $6 - 3 = 3$.

5. *Advanced.* At Actu-Basics Insurance, a fictitious company, each year a policyholder in the “bonus” class stays there with proportion 0.9 and moves to “malus” with 0.1; a “malus” policyholder moves to “bonus” with 0.3 and stays “malus” with 0.7. Matrix $P = \begin{pmatrix} 0.9 & 0.1 \\ 0.3 & 0.7 \end{pmatrix}$ (row: starting class). The portfolio has 800 “bonus” and 200 “malus”. a) Split after 1 year. b) After 2 years, using $P \times P$. c) Stable split $(u, v)$ with $u + v = 1{,}000$. **Answer:** a) $(800, 200) \times P = (800 \times 0.9 + 200 \times 0.3, \; 800 \times 0.1 + 200 \times 0.7) = (780, 220)$. b) $P \times P = \begin{pmatrix} 0.84 & 0.16 \\ 0.48 & 0.52 \end{pmatrix}$, and $(800, 200) \times P \times P = (672 + 96, \; 128 + 104) = (768, 232)$. c) Stable: $0.1 \times u = 0.3 \times v$ (as many leaving “bonus” as entering it) and $u + v = 1{,}000$. System: $-0.1 \times u + 0.3 \times v = 0$, $u + v = 1{,}000$; $\det = -0.1 - 0.3 = -0.4$; $u = \frac{0 - 0.3 \times 1{,}000}{-0.4} = 750$ and $v = \frac{-0.1 \times 1{,}000 - 0}{-0.4} = 250$.

## Key points

- $n \times m$ matrix: $n$ rows, $m$ columns; $a_{ij}$ row $i$, column $j$.
- $(A \times B)_{ij} = \sum_k a_{ik} \times b_{kj}$; $(n \times m)$ times $(m \times p)$ gives $n \times p$; $A \times B \neq B \times A$.
- $\det = a \times d - b \times c$; zero if the rows are proportional.
- $A^{-1} = \frac{1}{\det A} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$, if $\det A \neq 0$.
- Cramer: $x = \frac{d \times e - b \times f}{\det A}$, $y = \frac{a \times f - c \times e}{\det A}$.
