# Lecture 8 — Systems of Equations and Gaussian Elimination

| 📅 Date | June 18, 2026 |
|---------|--------------|

## Lecture 8: Systems of Linear Equations, Gaussian Elimination, Row Echelon Form, and Week 2 Review

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 2

**Session:** 8 of 24

**Duration:** 90 Minutes

**Prerequisites:** Sessions 5–7 (Linear Combinations, Basis, Matrices)

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Translate a system of equations into matrix form $A\mathbf{x} = \mathbf{b}$

✓ Form the augmented matrix and apply elementary row operations

✓ Perform Gaussian elimination to reach row echelon form (REF)

✓ Solve via back substitution

✓ Reduce to RREF (reduced row echelon form)

✓ Classify systems as having a unique solution, infinitely many solutions, or no solution

✓ Pass the Week 2 Review Quiz

---

## Why Are We Learning This?

Every time you use `np.linalg.solve()` in Python, Gaussian elimination (or a variant of it) is what runs under the hood. Understanding this algorithm gives you:

- **Debugging power:** When a system "fails to solve," you'll know whether it's because the system is inconsistent (no solution) or underdetermined (infinitely many solutions).
- **Rank intuition:** The number of pivots in REF equals the rank of the matrix — the concept that controls dimensionality in PCA, invertibility, and neural network capacity.
- **Foundation for everything ahead:** Matrix inverses (Session 11), determinants (Session 11), least squares (Session 12), and eigenvalues (Session 13) all build on this.

---

## Part 1: Systems of Linear Equations

### What Is a System?

A **system of linear equations** is a set of equations that must all be satisfied simultaneously:

$$x + 2y = 5$$
$$3x + y = 5$$

The goal: find values of $x$ and $y$ that make both equations true at the same time.

### Geometric Interpretation (2D)

Each equation in 2D is a **line**. The solution is where the lines **intersect**.

| Situation | Lines | Solutions |
|-----------|-------|-----------|
| One intersection point | Lines cross | **Unique solution** |
| Lines are identical | Same line | **Infinitely many solutions** |
| Lines are parallel | Never meet | **No solution** |

### Example 1: Solving by Substitution

$$x + 2y = 5 \quad \text{...(1)}$$
$$3x + y = 5 \quad \text{...(2)}$$

From (1): $x = 5 - 2y$. Into (2): $3(5 - 2y) + y = 5 \implies 15 - 6y + y = 5 \implies -5y = -10 \implies y = 2$.

Back: $x = 5 - 2(2) = 1$.

**Solution:** $(x, y) = (1, 2)$.

Substitution works for small systems but becomes impractical for 100 or 1000 equations. We need a systematic algorithm.

---

## Part 2: Matrix Form — $A\mathbf{x} = \mathbf{b}$

### Converting to Matrix Form

The system above can be written as:

$$\begin{pmatrix} 1 & 2 \\ 3 & 1 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 5 \\ 5 \end{pmatrix}$$

In general:

$$A\mathbf{x} = \mathbf{b}$$

where:
- $A$ = coefficient matrix ($m \times n$)
- $\mathbf{x}$ = unknown vector ($n \times 1$)
- $\mathbf{b}$ = right-hand side ($m \times 1$)

### Example 2: Larger System

$$2x + y - z = 8$$
$$-3x - y + 2z = -11$$
$$-2x + y + 2z = -3$$

Matrix form:

$$\begin{pmatrix} 2 & 1 & -1 \\ -3 & -1 & 2 \\ -2 & 1 & 2 \end{pmatrix} \begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 8 \\ -11 \\ -3 \end{pmatrix}$$

---

## Part 3: The Augmented Matrix

### Formation

We combine $A$ and $\mathbf{b}$ into a single matrix by appending $\mathbf{b}$ as an extra column:

$$[A \mid \mathbf{b}] = \left(\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ -3 & -1 & 2 & -11 \\ -2 & 1 & 2 & -3 \end{array}\right)$$

From now on, we work with this augmented matrix. Every operation we apply to the rows represents a valid algebraic operation on the original equations.

---

## Part 4: Elementary Row Operations

Three operations that **do not change the solution set**:

| Operation | Notation | What it does |
|-----------|----------|-------------|
| **Swap** two rows | $R_i \leftrightarrow R_j$ | Reorder equations |
| **Scale** a row by a nonzero constant | $R_i \leftarrow c \cdot R_i$ | Multiply an equation by a constant |
| **Replace** a row with itself plus a multiple of another | $R_i \leftarrow R_i + c \cdot R_j$ | Add a multiple of one equation to another |

These are the only tools we need.

---

## Part 5: Gaussian Elimination — The Algorithm

### Goal

Transform the augmented matrix into **row echelon form** (REF): an upper-triangular staircase pattern where each row's first nonzero entry (the **pivot**) is to the right of the row above it.

### Algorithm (Forward Elimination)

1. Start with the leftmost column that has a nonzero entry.
2. If the top entry in that column is 0, swap rows to get a nonzero entry there. This is the **pivot**.
3. Use the Replace operation to eliminate all entries below the pivot.
4. Move to the next column and next row. Repeat.

### Example 3: Step-by-Step Gaussian Elimination

Solve the system from Example 2:

$$\left(\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ -3 & -1 & 2 & -11 \\ -2 & 1 & 2 & -3 \end{array}\right)$$

**Step 1:** Eliminate below the pivot $a_{11} = 2$.

$R_2 \leftarrow R_2 + \frac{3}{2}R_1$: $(-3 + 3, -1 + 1.5, 2 - 1.5, -11 + 12) = (0, 0.5, 0.5, 1)$

$R_3 \leftarrow R_3 + R_1$: $(-2 + 2, 1 + 1, 2 - 1, -3 + 8) = (0, 2, 1, 5)$

$$\left(\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ 0 & 0.5 & 0.5 & 1 \\ 0 & 2 & 1 & 5 \end{array}\right)$$

**Step 2:** Eliminate below the pivot $a_{22} = 0.5$.

$R_3 \leftarrow R_3 - 4R_2$: $(0, 2 - 2, 1 - 2, 5 - 4) = (0, 0, -1, 1)$

$$\left(\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ 0 & 0.5 & 0.5 & 1 \\ 0 & 0 & -1 & 1 \end{array}\right)$$

This is now in **row echelon form**. The pivots are 2, 0.5, and −1.

---

## Part 6: Back Substitution

From REF, we read off solutions starting from the bottom row.

**Row 3:** $-z = 1 \implies z = -1$

**Row 2:** $0.5y + 0.5(-1) = 1 \implies 0.5y = 1.5 \implies y = 3$

**Row 1:** $2x + 3 - (-1) = 8 \implies 2x + 4 = 8 \implies x = 2$

**Solution:** $(x, y, z) = (2, 3, -1)$

**Verify in original equations:**
- $2(2) + 3 - (-1) = 4 + 3 + 1 = 8$ ✓
- $-3(2) - 3 + 2(-1) = -6 - 3 - 2 = -11$ ✓
- $-2(2) + 3 + 2(-1) = -4 + 3 - 2 = -3$ ✓

---

## Part 7: Reduced Row Echelon Form (RREF)

### Going Further

RREF adds two extra conditions beyond REF:

1. Each pivot is **1** (divide each row by its pivot).
2. Each pivot is the **only nonzero entry in its column** (eliminate above pivots too).

Continuing from our REF:

$$\left(\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ 0 & 0.5 & 0.5 & 1 \\ 0 & 0 & -1 & 1 \end{array}\right)$$

**Make pivots equal to 1:**

$R_1 \leftarrow \frac{1}{2}R_1$, $R_2 \leftarrow 2R_2$, $R_3 \leftarrow -R_3$:

$$\left(\begin{array}{ccc|c} 1 & 0.5 & -0.5 & 4 \\ 0 & 1 & 1 & 2 \\ 0 & 0 & 1 & -1 \end{array}\right)$$

**Eliminate above pivots (back-upward):**

$R_2 \leftarrow R_2 - R_3$: $(0, 1, 0, 3)$

$R_1 \leftarrow R_1 + 0.5R_3$: $(1, 0.5, 0, 3.5)$

$R_1 \leftarrow R_1 - 0.5R_2$: $(1, 0, 0, 2)$

$$\left(\begin{array}{ccc|c} 1 & 0 & 0 & 2 \\ 0 & 1 & 0 & 3 \\ 0 & 0 & 1 & -1 \end{array}\right)$$

The solution is now readable directly: $x = 2$, $y = 3$, $z = -1$.

---

## Part 8: Solution Types

### Unique Solution

All variables are pivot variables. The RREF looks like the identity:

$$\left(\begin{array}{ccc|c} 1 & 0 & 0 & a \\ 0 & 1 & 0 & b \\ 0 & 0 & 1 & c \end{array}\right) \implies (x, y, z) = (a, b, c)$$

### No Solution (Inconsistent)

A row of the form $[0 \; 0 \; 0 \mid c]$ with $c \neq 0$ means $0 = c$, which is impossible:

$$\left(\begin{array}{ccc|c} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 5 \end{array}\right) \implies 0 = 5 \quad \text{CONTRADICTION}$$

**No solution.** The system is **inconsistent**.

### Infinitely Many Solutions

Fewer pivots than unknowns means some variables are **free** (can take any value):

$$\left(\begin{array}{ccc|c} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{array}\right)$$

Two pivots (columns 1 and 3), three unknowns. Column 2 has no pivot, so $y$ is a free variable.

$$x = 3 - 2y, \quad z = 1, \quad y = \text{anything}$$

Solution: $(x, y, z) = (3 - 2t, t, 1)$ for any $t \in \mathbb{R}$.

### Summary Table

| Pivots vs unknowns | Row $[0 \cdots 0 \mid c \neq 0]$? | Solution type |
|--------------------|-------------------------------------|---------------|
| Pivots = unknowns | No | **Unique** |
| Pivots < unknowns | No | **Infinite** (free variables) |
| Any | Yes | **None** (inconsistent) |

### Connection to Rank

The number of pivots = $\text{rank}(A)$.

- Unique solution: $\text{rank}(A) = n$ (number of unknowns) and $\text{rank}([A|\mathbf{b}]) = n$.
- Infinite solutions: $\text{rank}(A) < n$ and $\text{rank}([A|\mathbf{b}]) = \text{rank}(A)$.
- No solution: $\text{rank}([A|\mathbf{b}]) > \text{rank}(A)$.

---

## Part 9: Applications

### Linear Regression (Least Squares Preview)

The equation $X\mathbf{w} = \mathbf{y}$ (data times weights = labels) is almost always overdetermined (more equations than unknowns). There's no exact solution. Instead, we find the $\mathbf{w}$ that minimizes $\|X\mathbf{w} - \mathbf{y}\|^2$. This leads to the **normal equation**:

$$X^T X \mathbf{w} = X^T \mathbf{y}$$

This is a square system that can be solved by Gaussian elimination. We'll derive this in Session 12.

### Network Flow / Circuit Analysis

Kirchhoff's laws in electrical circuits produce systems of linear equations. Solving them determines currents and voltages.

### Computer Graphics

Finding intersections of rays with surfaces (ray tracing) requires solving systems of equations for each pixel.

### Computational Complexity

Gaussian elimination on an $n \times n$ system requires $O(n^3)$ operations. For $n = 1000$, that's about a billion operations — fast on modern computers. For $n = 1{,}000{,}000$ (large-scale ML), specialized iterative methods are needed.

---

## Key Concepts Summary

| Concept | Definition |
|---------|-----------|
| System $A\mathbf{x} = \mathbf{b}$ | Matrix equation encoding all the linear equations |
| Augmented matrix $[A\|\mathbf{b}]$ | Combined matrix for row reduction |
| Row operations | Swap, scale, replace — don't change solutions |
| REF | Upper triangular staircase with pivots |
| RREF | REF + pivots are 1 + only nonzero in their column |
| Pivot | First nonzero entry in a row of REF |
| Back substitution | Solve from bottom row upward |
| Rank | Number of pivots |
| Free variable | Unknown without a pivot (can be anything) |

---

## Common Mistakes

**Mistake 1: Forgetting to apply the row operation to the augmented column too.**

When doing $R_2 \leftarrow R_2 + cR_1$, you must also update the entry in the $\mathbf{b}$ column.

**Mistake 2: Dividing by zero during elimination.**

If the pivot position is zero, swap rows first. Never divide by zero.

**Mistake 3: Confusing REF and RREF.**

REF only requires zeros below each pivot. RREF also requires zeros above each pivot and pivots equal to 1.

**Mistake 4: Declaring "no solution" when there are free variables.**

A row of all zeros $[0\;0\;\cdots\;0\mid 0]$ is fine — it's a trivially true equation ($0 = 0$). Only $[0\;0\;\cdots\;0\mid c \neq 0]$ means no solution.

---

## Practice Problems

### Easy

1. Write in matrix form: $3x - y = 7$, $x + 2y = 4$.

2. Form the augmented matrix for: $x + y + z = 6$, $2x - y + z = 3$, $x + 3y - z = 2$.

3. Apply $R_2 \leftarrow R_2 - 3R_1$ to: $\left(\begin{array}{cc|c} 1 & 2 & 5 \\ 3 & 8 & 20 \end{array}\right)$

4. Solve by back substitution from REF: $\left(\begin{array}{cc|c} 1 & 3 & 7 \\ 0 & 1 & 2 \end{array}\right)$

### Medium

5. Use Gaussian elimination to solve: $x + y = 3$, $2x - y = 3$.

6. Solve the system: $x + 2y - z = 4$, $2x + y + z = 3$, $3x + 3y = 7$.

7. Classify the solution type: $x + y = 2$, $2x + 2y = 5$.

8. Classify the solution type: $x + y = 2$, $2x + 2y = 4$.

### Challenge

9. Solve using RREF: $w + x + y + z = 4$, $2w + x - y + z = 2$, $3w + 2x + z = 6$.

10. A neural network has the equation $W\mathbf{x} = \mathbf{y}$ where $W = \begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$ and $\mathbf{y} = \begin{pmatrix} 5 \\ 15 \end{pmatrix}$. Can you find a unique $\mathbf{x}$? What does this say about the weight matrix?

---

## Solutions

### Easy

1. $\begin{pmatrix} 3 & -1 \\ 1 & 2 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 7 \\ 4 \end{pmatrix}$

2. $\left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 2 & -1 & 1 & 3 \\ 1 & 3 & -1 & 2 \end{array}\right)$

3. $\left(\begin{array}{cc|c} 1 & 2 & 5 \\ 0 & 2 & 5 \end{array}\right)$

4. $y = 2$, $x + 3(2) = 7 \implies x = 1$. Solution: $(1, 2)$.

### Medium

5. Augmented: $\left(\begin{array}{cc|c} 1 & 1 & 3 \\ 2 & -1 & 3 \end{array}\right)$. $R_2 \leftarrow R_2 - 2R_1$: $\left(\begin{array}{cc|c} 1 & 1 & 3 \\ 0 & -3 & -3 \end{array}\right)$. $y = 1$, $x = 2$.

6. Augmented: $\left(\begin{array}{ccc|c} 1 & 2 & -1 & 4 \\ 2 & 1 & 1 & 3 \\ 3 & 3 & 0 & 7 \end{array}\right)$. After elimination: $\left(\begin{array}{ccc|c} 1 & 2 & -1 & 4 \\ 0 & -3 & 3 & -5 \\ 0 & 0 & 0 & 0 \end{array}\right)$. Two pivots, three unknowns → $z$ is free. $y = \frac{5 + 3z}{3}$, $x = 4 - 2y + z$. Infinite solutions parameterized by $z$.

7. $\left(\begin{array}{cc|c} 1 & 1 & 2 \\ 2 & 2 & 5 \end{array}\right) \to \left(\begin{array}{cc|c} 1 & 1 & 2 \\ 0 & 0 & 1 \end{array}\right)$. Row $[0\;0\mid 1]$: $0 = 1$. **No solution** (inconsistent).

8. $\left(\begin{array}{cc|c} 1 & 1 & 2 \\ 2 & 2 & 4 \end{array}\right) \to \left(\begin{array}{cc|c} 1 & 1 & 2 \\ 0 & 0 & 0 \end{array}\right)$. One pivot, two unknowns → $y$ free. $x = 2 - y$. **Infinitely many solutions.**

### Challenge

9. Three equations, four unknowns → at most 3 pivots, so at least one free variable. After RREF: $w$, $x$, $y$ are pivot variables, $z$ is free. Solution is a 1-parameter family.

10. $\det(W) = 6 - 6 = 0$. The matrix is singular. $R_2 = 3R_1$: $\left(\begin{array}{cc|c} 1 & 2 & 5 \\ 0 & 0 & 0 \end{array}\right)$. One pivot, two unknowns → $y$ free: $x = 5 - 2y$. No unique solution. The weight matrix has dependent rows, meaning both neurons compute the same linear function (one is 3× the other). The layer has rank 1 — effectively only one neuron.

---

## Week 2 Review Quiz

**Instructions:** Complete without notes. Score: /20.

### Section A: Concepts (1 point each)

**Q1.** A set of vectors that is both linearly independent and spans the space is called a \_\_\_\_\_.

**Q2.** The dimension of $\mathbb{R}^5$ is \_\_\_\_\_.

**Q3.** True or false: $AB = BA$ for all matrices $A$ and $B$.

**Q4.** What does a row $[0\;0\;0\mid 5]$ in an augmented matrix mean?

**Q5.** For an orthonormal basis, $P^{-1} = $ \_\_\_\_\_.

### Section B: Computation (2 points each)

**Q6.** Express $(4, 7)$ as a linear combination of $(1, 2)$ and $(2, 1)$. Find $c_1$ and $c_2$.

**Q7.** Compute: $\begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix} \begin{pmatrix} 1 & 4 \\ 2 & 1 \end{pmatrix}$

**Q8.** Find the coordinates of $\mathbf{v} = (5, 1)$ in basis $B = \{(1, 1), (1, -1)\}$.

**Q9.** Solve using Gaussian elimination: $x + 3y = 10$, $2x + y = 5$.

**Q10.** What is the rank of $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 0 & 1 & 1 \end{pmatrix}$?

### Section C: Application (3 points each)

**Q11.** A dataset has 5 features but rank 3. How many features are redundant? If you ran PCA, how many principal components would capture all the variance?

**Q12.** A neural network layer has weight matrix $W = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \end{pmatrix}$ and bias $\mathbf{b} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$. Compute the output for $\mathbf{x} = \begin{pmatrix} 1 \\ -1 \\ 2 \end{pmatrix}$. What is the rank of $W$?

---

### Quiz Answer Key

**A1.** Basis.

**A2.** 5.

**A3.** False. Matrix multiplication is not commutative.

**A4.** The system is inconsistent (no solution). It claims $0 = 5$.

**A5.** $P^T$ (the transpose).

**A6.** $c_1 + 2c_2 = 4$, $2c_1 + c_2 = 7$. Solution: $c_1 = \frac{10}{-3}$... Let me redo: $c_1 + 2c_2 = 4$, $2c_1 + c_2 = 7$. From eq. 1: $c_1 = 4 - 2c_2$. Into eq. 2: $8 - 4c_2 + c_2 = 7 \implies c_2 = \frac{1}{3}$, but let me use cleaner numbers. Actually: subtract 2×eq.1 from eq.2: $(2c_1 + c_2) - 2(c_1 + 2c_2) = 7 - 8 \implies -3c_2 = -1 \implies c_2 = 1/3$, $c_1 = 4 - 2/3 = 10/3$. So $c_1 = 10/3, c_2 = 1/3$.

**A7.** $\begin{pmatrix} 2 & 8 \\ 7 & 7 \end{pmatrix}$

**A8.** $c_1 + c_2 = 5$, $c_1 - c_2 = 1$. $c_1 = 3, c_2 = 2$. $[\mathbf{v}]_B = (3, 2)$.

**A9.** $\left(\begin{array}{cc|c} 1 & 3 & 10 \\ 2 & 1 & 5 \end{array}\right) \to \left(\begin{array}{cc|c} 1 & 3 & 10 \\ 0 & -5 & -15 \end{array}\right)$. $y = 3$, $x = 10 - 9 = 1$. $(x, y) = (1, 3)$.

**A10.** Row 2 = 2 × Row 1 → dependent. After elimination: 2 pivots. Rank = 2.

**A11.** 2 features are redundant (5 − 3). PCA needs 3 principal components for all variance.

**A12.** $W\mathbf{x} + \mathbf{b} = \begin{pmatrix} 1 + 0 + 4 \\ 0 - 1 + 2 \end{pmatrix} = \begin{pmatrix} 5 \\ 1 \end{pmatrix}$. Rank of $W$: columns $(1,0)$, $(0,1)$, $(2,1)$. First two are standard basis, so rank = 2 (full row rank).

---

## Homework

Complete all practice problems and the Review Quiz.

**Coding lab:** Complete the Session 8 Python lab.

**Watch:** "Essence of Linear Algebra — Chapter 7: Inverse Matrices, Column Space, and Null Space" by 3Blue1Brown.

**Look ahead:** Week 3 — Row/Column Space, Rank, Linear Transformations, Determinants.
