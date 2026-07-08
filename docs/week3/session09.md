# Lecture 9 — Row Space, Column Space, Rank, and Data Science

| 📅 Date | June 22, 2026 |
|---------|--------------|

## Lecture 9: Row Space, Column Space, Null Space, Rank, and Applications in Data Science

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 3

**Session:** 9 of 24

**Duration:** 90 Minutes

**Prerequisites:** Sessions 5–8 (Basis, Matrices, Gaussian Elimination)

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Identify and compute the column space, row space, and null space of a matrix

✓ Compute the rank of a matrix and explain what it tells you about the data

✓ Apply the rank-nullity theorem

✓ Use rank analysis to detect redundant features in real datasets

✓ Analyze FIFA World Cup player and team data using subspace concepts

---

## Why Are We Learning This?

Session 8 introduced $A\mathbf{x} = \mathbf{b}$ and Gaussian elimination. This session answers deeper questions about the matrix $A$ itself:

- **What outputs can $A$ produce?** → Column space
- **What inputs does $A$ collapse to zero?** → Null space
- **How complex is $A$ really?** → Rank

> **The rank of a matrix tells you the true dimensionality of your data.** A dataset with 20 statistical categories but rank 5 means only 5 independent dimensions of information exist — the rest is redundancy.

This is the mathematical foundation behind PCA, feature selection, and understanding when models are over-parameterized.

---

## Running Example: FIFA World Cup Data

Throughout this session, we'll analyze a simplified player statistics matrix from a World Cup tournament. Each row is a player, each column is a statistic:

|  | Goals | Assists | Shots | Passes | Tackles | Interceptions |
|--|-------|---------|-------|--------|---------|---------------|
| **Mbappé** | 8 | 3 | 25 | 120 | 4 | 2 |
| **Messi** | 7 | 3 | 18 | 185 | 3 | 3 |
| **Griezmann** | 1 | 4 | 8 | 160 | 12 | 10 |
| **Modric** | 1 | 2 | 10 | 210 | 15 | 14 |
| **Gvardiol** | 0 | 1 | 3 | 95 | 22 | 18 |

This matrix $X$ is $5 \times 6$. What can we learn about it using row space, column space, and rank?

---

## Part 1: The Four Fundamental Subspaces

Every matrix $A$ (size $m \times n$) has four fundamental subspaces:

| Subspace | Lives in | Dimension | What it tells you |
|----------|----------|-----------|-------------------|
| **Column space** $C(A)$ | $\mathbb{R}^m$ | $r$ (rank) | What outputs $A\mathbf{x}$ can reach |
| **Row space** $C(A^T)$ | $\mathbb{R}^n$ | $r$ (rank) | Which input directions actually matter |
| **Null space** $N(A)$ | $\mathbb{R}^n$ | $n - r$ | Which inputs $A$ kills (maps to zero) |
| **Left null space** $N(A^T)$ | $\mathbb{R}^m$ | $m - r$ | Which outputs are unreachable |

The rank $r$ connects all four: $\dim(C(A)) = \dim(C(A^T)) = r$.

---

## Part 2: Column Space

### Definition

The **column space** of $A$ is the set of all possible linear combinations of $A$'s columns:

$$C(A) = \{A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n\} = \text{span of the columns of } A$$

### What It Means

The column space answers: **for which vectors $\mathbf{b}$ does $A\mathbf{x} = \mathbf{b}$ have a solution?**

$A\mathbf{x} = \mathbf{b}$ is solvable if and only if $\mathbf{b}$ is in the column space of $A$.

### Example 1: Column Space of a 3×2 Matrix

$$A = \begin{pmatrix} 1 & 3 \\ 2 & 1 \\ 0 & 2 \end{pmatrix}$$

Column space $= \text{span}\{(1,2,0), (3,1,2)\}$.

These two columns are independent (not parallel), so $C(A)$ is a 2-dimensional plane through the origin in $\mathbb{R}^3$.

Any $\mathbf{b}$ that lies on this plane can be reached by $A\mathbf{x} = \mathbf{b}$. Any $\mathbf{b}$ off this plane cannot.

### FIFA Application: What Player Profiles Are Achievable?

Each column of our World Cup matrix represents a statistical dimension. The column space represents all possible "composite player profiles" — any linear combination of the stats columns.

If the column space has dimension 4 (out of 6 stats), it means the 6 statistics only capture 4 independent dimensions of player performance. Two stats are redundant combinations of the others.

---

## Part 3: Row Space

### Definition

The **row space** of $A$ is the set of all linear combinations of $A$'s rows:

$$C(A^T) = \text{span of the rows of } A$$

### What It Means

The row space tells you which directions in the input space actually influence the output.

### Key Property

The row space has the **same dimension** as the column space. This is a remarkable fact:

$$\dim(\text{row space}) = \dim(\text{column space}) = \text{rank}(A)$$

### Finding a Basis for the Row Space

Row-reduce $A$ to REF. The nonzero rows of the REF form a basis for the row space.

### Example 2

$$A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 0 & 1 & 1 \end{pmatrix} \xrightarrow{\text{REF}} \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{pmatrix}$$

Row space basis: $\{(1, 2, 3), (0, 1, 1)\}$. Dimension = 2. The third row was dependent.

### FIFA Application: Independent Players

In our World Cup matrix, each row is a player. The row space tells us how many genuinely distinct playing styles exist in our dataset. If rank = 3 out of 5 players, then only 3 players represent unique performance profiles — the other 2 are (approximately) linear combinations of the first 3.

This is exactly what scouts look for: players who bring a **new dimension** to the squad that isn't redundant with existing players.

---

## Part 4: Null Space (Kernel)

### Definition

The **null space** (or **kernel**) of $A$ is the set of all vectors that $A$ maps to zero:

$$N(A) = \{\mathbf{x} \in \mathbb{R}^n : A\mathbf{x} = \mathbf{0}\}$$

### What It Means

The null space contains the directions that $A$ **cannot see** — inputs that produce zero output. These are the "blind spots" of the matrix.

### Finding the Null Space

Solve $A\mathbf{x} = \mathbf{0}$ using Gaussian elimination. The free variables parameterize the null space.

### Example 3

$$A = \begin{pmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \end{pmatrix} \xrightarrow{\text{RREF}} \begin{pmatrix} 1 & 2 & 1 \\ 0 & 0 & 0 \end{pmatrix}$$

One pivot ($x_1$), two free variables ($x_2, x_3$). From RREF: $x_1 = -2x_2 - x_3$.

$$N(A) = \left\{ x_2 \begin{pmatrix} -2 \\ 1 \\ 0 \end{pmatrix} + x_3 \begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix} : x_2, x_3 \in \mathbb{R} \right\}$$

Null space basis: $\{(-2, 1, 0), (-1, 0, 1)\}$. Dimension = 2.

### FIFA Application: What Stats Don't Differentiate?

If the null space of the player matrix is nontrivial, there exist combinations of statistics that produce the same value for all players. For instance, if "Goals + Assists − 0.5×Shots ≈ 0" for every player, then this combination is in (or near) the null space — it doesn't help distinguish players.

In scouting analytics, null space analysis reveals **redundant metrics**: statistics that seem different but carry the same information.

---

## Part 5: Rank

### Definition

The **rank** of a matrix is:

$$\text{rank}(A) = \dim(C(A)) = \dim(C(A^T)) = \text{number of pivots in REF}$$

### What Rank Tells You

| rank$(A)$ | Meaning |
|-----------|---------|
| $= \min(m, n)$ | **Full rank** — maximum information, no redundancy |
| $< \min(m, n)$ | **Rank-deficient** — some rows/columns are redundant |
| $= 1$ | All rows are multiples of one row (or all columns are multiples of one column) |
| $= 0$ | Zero matrix — no information at all |

### Example 4: Computing Rank

$$A = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 1 & 1 & 3 \end{pmatrix} \xrightarrow{\text{REF}} \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{pmatrix}$$

Two pivots → rank = 2. Row 3 was the sum of rows 1 and 2. Column 3 is the sum of columns 1 and 2.

### FIFA Application: True Dimensionality of Player Data

Our $5 \times 6$ player matrix has at most rank 5 (limited by the number of players). But what is it really?

If rank = 3, it means:
- Only 3 out of 6 statistics are independently informative.
- The other 3 can be predicted from those 3.
- PCA would need only 3 components to explain all the variance.
- A scatter model with 3 features would be as good as one with 6.

This is a fundamental insight for feature engineering in sports analytics.

---

## Part 6: The Rank-Nullity Theorem

### Statement

For an $m \times n$ matrix $A$:

$$\text{rank}(A) + \text{nullity}(A) = n$$

where nullity$(A) = \dim(N(A))$.

### In Words

Every dimension of the input space is either used (contributes to the output) or wasted (maps to zero). There is no third option.

$$\underbrace{\text{rank}}_{\text{productive dimensions}} + \underbrace{\text{nullity}}_{\text{wasted dimensions}} = \underbrace{n}_{\text{total input dimensions}}$$

### Example 5

$A$ is $3 \times 4$ with rank 2:

$$\text{nullity} = 4 - 2 = 2$$

The null space is 2-dimensional. There's a 2D "plane of blindness" in the input — a whole family of inputs that $A$ can't tell apart.

### FIFA Application

If we have 6 statistics and rank = 4, then nullity = 2. There are 2 independent "directions" in stat-space that don't help distinguish players. Finding those directions tells you which statistics are redundant and can be dropped without losing information.

---

## Part 7: Applications in Data Science

### Feature Redundancy Detection

Given a dataset matrix $X$ ($n$ samples × $p$ features):

$$\text{rank}(X) = \text{number of truly independent features}$$

If rank$(X) < p$, some features are linear combinations of others. You can safely remove them.

### When $A\mathbf{x} = \mathbf{b}$ Has No Solution — Least Squares

If $\mathbf{b}$ is not in $C(A)$, there's no exact solution to $A\mathbf{x} = \mathbf{b}$. The best approximation is:

$$\hat{\mathbf{x}} = \arg\min \|A\mathbf{x} - \mathbf{b}\|^2$$

This projects $\mathbf{b}$ onto $C(A)$. We'll derive this fully in Session 12.

### Neural Network Capacity

A weight matrix $W$ of rank $r$ can only produce outputs in an $r$-dimensional subspace. If $W$ is $100 \times 50$ but rank 10, the layer effectively has only 10 neurons worth of capacity.

---

## Part 8: FIFA World Cup Analytics — Deep Dive

### Scenario: Analyzing 2022 World Cup Performance

We have a matrix $X$ where each row is a team's aggregate performance across the group stage:

|  | Goals | xG | Possession% | Pass Accuracy% | Tackles Won | Shots on Target |
|--|-------|-----|-------------|----------------|-------------|-----------------|
| **Argentina** | 5 | 4.2 | 54 | 86 | 42 | 14 |
| **France** | 6 | 5.1 | 50 | 83 | 38 | 16 |
| **Morocco** | 4 | 2.8 | 42 | 78 | 55 | 8 |
| **Croatia** | 3 | 3.5 | 52 | 88 | 45 | 10 |
| **Brazil** | 5 | 5.0 | 58 | 89 | 35 | 15 |
| **England** | 9 | 7.2 | 56 | 85 | 40 | 20 |

### Column Space: What Performance Profiles Are Possible?

$C(X)$ = span of the 6 stat columns in $\mathbb{R}^6$ (one dimension per team). Any point in this column space is a "feasible" weighted combination of these statistical dimensions.

If rank = 4, only 4 stat dimensions are independent. The scouting department only needs 4 numbers to characterize a team's group-stage performance.

### Row Space: How Many Distinct Playing Styles?

$C(X^T)$ = span of the team rows. If rank = 4, only 4 of the 6 teams brought genuinely different playing styles. Two teams' profiles are linear combinations of the others.

Morocco's defensive style (low possession, high tackles) likely contributes an independent direction. Argentina and France might be partially redundant (similar attacking profiles).

### Null Space: Which Stats Don't Matter?

If there's a vector $\mathbf{w}$ in $N(X^T)$ such that $X^T\mathbf{w} = \mathbf{0}$, then $\mathbf{w}$ represents a combination of teams that zeroes out across all stats — suggesting those teams are linearly dependent.

More practically, if we find a vector $\mathbf{c}$ such that $X\mathbf{c} \approx \mathbf{0}$, the combination $c_1 \cdot \text{Goals} + c_2 \cdot \text{xG} + \cdots \approx 0$ for all teams. This tells us: these stats combined are redundant.

For example, Goals and xG (expected goals) are highly correlated. The null space might reveal that Goals − 1.1 × xG ≈ constant, so you only need one of them.

### Rank = The True Complexity of the Tournament

$$\text{rank}(X) = \text{number of independent dimensions needed to describe all team performances}$$

If rank = 3 for a 6-stat dataset, you can build a model using only 3 composite features (principal components) that captures everything.

---

## Key Concepts Summary

| Concept | Definition | How to Find |
|---------|-----------|-------------|
| Column space $C(A)$ | Span of columns | Pivot columns of $A$ form a basis |
| Row space $C(A^T)$ | Span of rows | Nonzero rows of REF form a basis |
| Null space $N(A)$ | Solutions to $A\mathbf{x} = \mathbf{0}$ | Solve RREF, free variables parameterize |
| Rank | Dimension of column/row space | Count pivots in REF |
| Nullity | Dimension of null space | $n - \text{rank}$ |
| Rank-nullity theorem | rank + nullity = $n$ | Always holds |

---

## Common Mistakes

**Mistake 1: Confusing column space with row space dimensions.**

They always have the same dimension (both equal rank), but they live in different spaces. Column space ⊂ $\mathbb{R}^m$, row space ⊂ $\mathbb{R}^n$.

**Mistake 2: Using the columns of the REF as a basis for the column space.**

Row operations change the column space! Use the pivot columns of the **original** matrix $A$, not the REF. (The nonzero rows of the REF are fine for the row space.)

**Mistake 3: Thinking rank can exceed both $m$ and $n$.**

rank$(A) \leq \min(m, n)$. A $5 \times 6$ matrix has rank at most 5.

**Mistake 4: Forgetting that the null space always contains the zero vector.**

$A\mathbf{0} = \mathbf{0}$ always. The question is whether there are *nonzero* vectors in the null space (nullity > 0).

---

## Practice Problems

### Easy

1. Find the rank of $\begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$.

2. Is $\mathbf{b} = (3, 5)$ in the column space of $A = \begin{pmatrix} 1 & 2 \\ 1 & 2 \end{pmatrix}$?

3. What is the nullity of a $4 \times 5$ matrix with rank 3?

4. Find the null space of $A = \begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}$.

### Medium

5. Find a basis for the column space and row space of $A = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 1 & 1 & 3 \end{pmatrix}$.

6. Find the null space of $A = \begin{pmatrix} 1 & 3 & 5 \\ 2 & 6 & 10 \end{pmatrix}$.

7. A dataset has 8 features and rank 5. How many features can be removed? What tool would you use to find which ones?

8. A $10 \times 3$ matrix has rank 3. What is the dimension of the null space? Can $A\mathbf{x} = \mathbf{b}$ be solved for every $\mathbf{b}$?

### Challenge

9. A World Cup analytics team measures 10 stats per player for 23 squad members. The $23 \times 10$ data matrix has rank 6. Interpret this: how many independent "performance dimensions" exist? How many stats are redundant? If you used PCA, how many components would capture all the variance?

10. Two players have stat vectors $\mathbf{p}_1 = (5, 3, 20, 150)$ and $\mathbf{p}_2 = (10, 6, 40, 300)$. Are they linearly dependent? What does this mean about their playing styles? Would a coach benefit from having both on the team?

---

## Solutions

### Easy

1. Row 2 = 3 × Row 1. Rank = 1.

2. $c_1(1) + c_2(2) = 3$ and $c_1(1) + c_2(2) = 5$. These can't both be true. No, $\mathbf{b}$ is not in $C(A)$.

3. Nullity = 5 − 3 = 2.

4. $x_1 + 2x_2 = 0 \implies x_1 = -2x_2$. Null space = $\text{span}\{(-2, 1)\}$.

### Medium

5. REF: $\begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{pmatrix}$. Rank = 2. Row space basis: $\{(1,0,2), (0,1,1)\}$. Pivot columns in original $A$ are columns 1 and 2. Column space basis: $\{(1,0,1), (0,1,1)\}$.

6. RREF: $\begin{pmatrix} 1 & 3 & 5 \\ 0 & 0 & 0 \end{pmatrix}$. $x_2, x_3$ free. $x_1 = -3x_2 - 5x_3$. Null space = $\text{span}\{(-3,1,0), (-5,0,1)\}$. Dimension = 2.

7. 8 − 5 = 3 features are redundant. Use PCA or check column dependencies to find which ones.

8. Nullity = 3 − 3 = 0. The only solution to $A\mathbf{x} = \mathbf{0}$ is $\mathbf{x} = \mathbf{0}$. But $A$ is $10 \times 3$, so $C(A)$ is 3-dimensional in $\mathbb{R}^{10}$ — most $\mathbf{b}$'s in $\mathbb{R}^{10}$ are NOT in the column space. So no, $A\mathbf{x} = \mathbf{b}$ usually can't be solved (it's overdetermined).

### Challenge

9. Six independent performance dimensions out of 10 stats. Four stats are redundant (expressible as combinations of the other 6). PCA would need 6 components for 100% variance. In practice, the first 3–4 might capture 95%+.

10. $\mathbf{p}_2 = 2\mathbf{p}_1$. Linearly dependent. Player 2 is a "scaled-up" version of Player 1 — same style, just twice the volume. A coach would NOT benefit from both because they bring the same type of contribution. Better to recruit a player whose stats are linearly independent of $\mathbf{p}_1$ (e.g., a defensive midfielder with high tackles, low goals).

---

## Reflection Questions

1. If a team's scouting database has 50 statistical features but rank 12, what should the analytics department do before building models?

2. Why does the rank of a weight matrix limit the expressiveness of a neural network layer?

3. In what sense is the null space the "opposite" of the column space?

4. A team roster has 23 players. Can the row space of the $23 \times 10$ stat matrix ever have dimension greater than 10? Why?

---

## Homework

Complete all practice problems.

**Coding lab:** Complete the Session 9 Python lab — includes a FIFA World Cup analytics project.

**Watch:** "Essence of Linear Algebra — Chapter 7: Column Space and Null Space" by 3Blue1Brown.

**Prepare for next session:** Linear Transformations, Rotations, Reflections, Scaling, Shearing.
