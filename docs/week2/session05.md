# Lecture 5 — Linear Combinations, Span, and Linear Independence

| 📅 Date | June 15, 2026 |
|---------|--------------|

## Lecture 5: Linear Combinations, Span, and Linear Independence

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 2

**Session:** 5 of 24

**Duration:** 90 Minutes

**Prerequisites:** Week 1 (Vectors, Dot Product, Cross Product, Norms)

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Construct linear combinations of vectors

✓ Define and visualize the span of a set of vectors

✓ Determine whether vectors are linearly independent or dependent

✓ Explain why linear independence matters for data, features, and neural networks

✓ Test for independence using elementary methods (and preview the determinant test)

---

## Why Are We Learning This?

Week 1 gave us the tools to work with individual vectors: add them, measure them, compare them.

Week 2 asks a deeper question:

> **What can a collection of vectors do together?**

This question is at the heart of linear algebra and turns out to be the key to understanding:

- **Neural networks:** A layer with $n$ neurons can represent any function that lives in the span of its weight vectors. More independent neurons = more expressive network.
- **Data science:** If your dataset has 100 features but only 12 are linearly independent, your data really lives in a 12-dimensional space. PCA (Session 14) exploits this.
- **Computer graphics:** RGB colors are linear combinations of three basis colors. Every color on your screen is a point in span{R, G, B}.
- **Compression:** If data can be well-approximated by a small number of independent vectors, you can compress it dramatically (JPEG, MP3, SVD).

---

## Connection to the Big Picture

| Concept | Where It Appears Later |
|---------|----------------------|
| Linear combination | Neural network layer: $\mathbf{y} = w_1\mathbf{x}_1 + w_2\mathbf{x}_2 + \cdots$ |
| Span | Expressiveness of a model, reachable outputs |
| Linear independence | Feature redundancy, matrix rank (Session 9), PCA (Session 14) |
| Basis (preview) | Coordinate systems, change of basis (Session 6) |

---

## Part 1: Scalar Multiplication (Quick Review)

Multiplying a vector by a scalar **scales** it:

$$c \cdot \mathbf{v} = c \cdot (v_1, v_2, \ldots, v_n) = (cv_1, cv_2, \ldots, cv_n)$$

| Scalar $c$ | Effect |
|-----------|--------|
| $c > 1$ | Stretches the vector (longer, same direction) |
| $0 < c < 1$ | Shrinks the vector |
| $c = 0$ | Collapses to the zero vector |
| $c = -1$ | Reverses direction |
| $c < 0$ | Reverses and scales |

**Example:**

$$\mathbf{v} = (2, 3)$$

$$2\mathbf{v} = (4, 6), \quad -\mathbf{v} = (-2, -3), \quad 0.5\mathbf{v} = (1, 1.5)$$

All scalar multiples of $\mathbf{v}$ lie on the **same line** through the origin. This line is the set $\{c\mathbf{v} : c \in \mathbb{R}\}$.

---

## Part 2: Linear Combinations

### Definition

A **linear combination** of vectors $\mathbf{v}_1, \mathbf{v}_2, \ldots, \mathbf{v}_k$ is any expression of the form:

$$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k$$

where $c_1, c_2, \ldots, c_k$ are scalars (real numbers), called **coefficients** or **weights**.

### Example 1: Basic Linear Combination

$$\mathbf{v}_1 = (1, 0), \quad \mathbf{v}_2 = (0, 1)$$

$$3\mathbf{v}_1 + 2\mathbf{v}_2 = 3(1,0) + 2(0,1) = (3, 0) + (0, 2) = (3, 2)$$

### Example 2: More Vectors

$$\mathbf{v}_1 = (1, 2), \quad \mathbf{v}_2 = (3, 1)$$

$$2\mathbf{v}_1 + (-1)\mathbf{v}_2 = (2, 4) + (-3, -1) = (-1, 3)$$

### The Big Question

Given vectors $\mathbf{v}_1, \mathbf{v}_2, \ldots, \mathbf{v}_k$ and a target vector $\mathbf{b}$:

> **Can we find coefficients $c_1, c_2, \ldots, c_k$ such that $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k = \mathbf{b}$?**

This is the fundamental question of linear algebra. It asks: "Is $\mathbf{b}$ reachable from these vectors?"

### Example 3: Can We Reach (5, 7)?

Given $\mathbf{v}_1 = (1, 2)$ and $\mathbf{v}_2 = (3, 1)$, can we write $(5, 7)$ as a linear combination?

We need $c_1$ and $c_2$ such that:

$$c_1(1, 2) + c_2(3, 1) = (5, 7)$$

This gives two equations:

$$c_1 + 3c_2 = 5$$

$$2c_1 + c_2 = 7$$

From equation 2: $c_2 = 7 - 2c_1$. Substituting into equation 1:

$$c_1 + 3(7 - 2c_1) = 5 \implies c_1 + 21 - 6c_1 = 5 \implies -5c_1 = -16 \implies c_1 = 3.2$$

$$c_2 = 7 - 2(3.2) = 0.6$$

**Verify:** $3.2(1, 2) + 0.6(3, 1) = (3.2, 6.4) + (1.8, 0.6) = (5, 7)$ ✓

Yes, $(5, 7)$ is a linear combination of $\mathbf{v}_1$ and $\mathbf{v}_2$.

### Neural Network Connection

A single neuron computes:

$$\text{output} = w_1 x_1 + w_2 x_2 + \cdots + w_n x_n + b$$

The part before the bias is a **linear combination** of the inputs $x_1, \ldots, x_n$ with learned weights $w_1, \ldots, w_n$.

A neural network layer with $m$ neurons computes $m$ different linear combinations of the same inputs simultaneously. The expressiveness of the layer depends on how many independent directions these linear combinations can cover — which is exactly the **span**.

---

## Part 3: Span

### Definition

The **span** of a set of vectors is the set of **all possible linear combinations** of those vectors:

$$\text{span}\{\mathbf{v}_1, \mathbf{v}_2, \ldots, \mathbf{v}_k\} = \{c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k : c_1, c_2, \ldots, c_k \in \mathbb{R}\}$$

### Geometric Intuition

| Vectors | Span | Geometry |
|---------|------|----------|
| One nonzero vector in $\mathbb{R}^2$ | A line through the origin | 1D subspace |
| Two non-parallel vectors in $\mathbb{R}^2$ | The entire plane $\mathbb{R}^2$ | 2D (everything) |
| Two parallel vectors in $\mathbb{R}^2$ | Just a line | Still 1D (redundant vector) |
| One nonzero vector in $\mathbb{R}^3$ | A line through the origin | 1D subspace |
| Two non-parallel vectors in $\mathbb{R}^3$ | A plane through the origin | 2D subspace |
| Three independent vectors in $\mathbb{R}^3$ | All of $\mathbb{R}^3$ | 3D (everything) |

### Example 4: Span of One Vector

$$\text{span}\{(1, 2)\} = \{c(1, 2) : c \in \mathbb{R}\} = \{(c, 2c) : c \in \mathbb{R}\}$$

This is the line $y = 2x$ — all scalar multiples of $(1, 2)$.

### Example 5: Span of Two Independent Vectors

$$\text{span}\{(1, 0), (0, 1)\} = \{c_1(1,0) + c_2(0,1) : c_1, c_2 \in \mathbb{R}\} = \{(c_1, c_2)\} = \mathbb{R}^2$$

These two vectors span the entire 2D plane. Every point in $\mathbb{R}^2$ can be reached.

### Example 6: Span of Two Parallel Vectors (Redundancy)

$$\text{span}\{(1, 2), (2, 4)\}$$

Since $(2, 4) = 2 \cdot (1, 2)$, the second vector adds nothing new.

$$\text{span}\{(1, 2), (2, 4)\} = \text{span}\{(1, 2)\}$$

This is still just the line $y = 2x$. The second vector is **redundant**.

### The Key Insight

Adding a vector to a set either:

1. **Expands the span** (adds a new dimension) — if the new vector points in a genuinely new direction.
2. **Does nothing** — if the new vector is already a linear combination of the existing ones.

This distinction is formalized by **linear independence**.

---

## Part 4: Linear Independence

### Definition

Vectors $\mathbf{v}_1, \mathbf{v}_2, \ldots, \mathbf{v}_k$ are **linearly independent** if the only solution to:

$$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k = \mathbf{0}$$

is $c_1 = c_2 = \cdots = c_k = 0$ (the **trivial solution**).

### What This Means in Plain Language

No vector in the set can be written as a linear combination of the others.

Each vector contributes something genuinely new — it points in a direction that cannot be reconstructed from the remaining vectors.

### Example 7: Independent Vectors

Are $(1, 0)$ and $(0, 1)$ linearly independent?

$$c_1(1, 0) + c_2(0, 1) = (0, 0)$$

$$\implies (c_1, c_2) = (0, 0)$$

Only the trivial solution works. ✓ **Independent.**

### Example 8: Independent Vectors (Less Obvious)

Are $(1, 2)$ and $(3, 1)$ linearly independent?

$$c_1(1, 2) + c_2(3, 1) = (0, 0)$$

System:

$$c_1 + 3c_2 = 0$$

$$2c_1 + c_2 = 0$$

From equation 1: $c_1 = -3c_2$. Into equation 2: $-6c_2 + c_2 = 0 \implies -5c_2 = 0 \implies c_2 = 0$.

Therefore $c_1 = 0$. Only the trivial solution. ✓ **Independent.**

### Example 9: Dependent Vectors

Are $(1, 2)$, $(3, 1)$, and $(5, 5)$ linearly independent?

Check: is $(5, 5)$ a linear combination of the first two?

$$c_1(1, 2) + c_2(3, 1) = (5, 5)$$

$$c_1 + 3c_2 = 5, \quad 2c_1 + c_2 = 5$$

Solving: $c_1 = 2, c_2 = 1$.

**Verify:** $2(1, 2) + 1(3, 1) = (2, 4) + (3, 1) = (5, 5)$ ✓

The third vector is a combination of the first two. ✗ **Dependent.**

This means: $2\mathbf{v}_1 + 1\mathbf{v}_2 + (-1)\mathbf{v}_3 = \mathbf{0}$ with coefficients $(2, 1, -1) \neq (0, 0, 0)$.

---

## Part 5: Key Rules and Intuition

### Maximum Independent Vectors

In $\mathbb{R}^n$, you can have **at most $n$** linearly independent vectors.

| Space | Max independent vectors | To span the whole space |
|-------|------------------------|------------------------|
| $\mathbb{R}^2$ | 2 | Need exactly 2 independent vectors |
| $\mathbb{R}^3$ | 3 | Need exactly 3 independent vectors |
| $\mathbb{R}^n$ | $n$ | Need exactly $n$ independent vectors |

### Quick Tests for Dependence

**Two vectors** are dependent if and only if one is a scalar multiple of the other (parallel).

**Three vectors in $\mathbb{R}^2$** are always dependent. You can't have 3 independent vectors in a 2D space.

**$k$ vectors in $\mathbb{R}^n$ with $k > n$** are always dependent.

### The Zero Vector

Any set containing the **zero vector** is automatically dependent, because:

$$1 \cdot \mathbf{0} + 0 \cdot \mathbf{v}_1 + 0 \cdot \mathbf{v}_2 + \cdots = \mathbf{0}$$

has the nontrivial solution $c_0 = 1, c_1 = c_2 = \cdots = 0$.

---

## Part 6: Testing Independence — Methods

### Method 1: Inspection (Two Vectors)

Two vectors $\mathbf{u}$ and $\mathbf{v}$ are dependent if and only if $\mathbf{u} = k\mathbf{v}$ for some scalar $k$.

Check: are the ratios of corresponding components all equal?

$$(2, 4, 6) \text{ and } (1, 2, 3): \quad \frac{2}{1} = \frac{4}{2} = \frac{6}{3} = 2 \quad \implies \text{Dependent}$$

$$(2, 4, 6) \text{ and } (1, 2, 4): \quad \frac{2}{1} = 2, \; \frac{6}{4} = 1.5 \quad \implies \text{Independent}$$

### Method 2: Solve the System

Set up $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots = \mathbf{0}$ and solve. If only the trivial solution exists, independent.

### Method 3: Determinant (Preview for Session 11)

For exactly $n$ vectors in $\mathbb{R}^n$, form a matrix with the vectors as columns. If the determinant is nonzero, the vectors are independent.

$$\text{det}\begin{pmatrix} 1 & 3 \\ 2 & 1 \end{pmatrix} = (1)(1) - (3)(2) = 1 - 6 = -5 \neq 0 \implies \text{Independent}$$

We will study determinants in detail in Session 11.

### Method 4: Cross Product (3D, Two Vectors)

Two 3D vectors are independent if and only if their cross product is nonzero (i.e., they are not parallel).

---

## Part 7: Applications in CS and AI

### Feature Engineering

In machine learning, each feature is a vector (column of the data matrix). If features are linearly dependent, you have redundancy:

- **Height in cm** and **Height in inches** are dependent ($\text{inches} = \text{cm} / 2.54$).
- A model using both gains nothing over using just one.
- Worse: dependent features cause **multicollinearity**, making regression coefficients unstable.

Checking for independence helps you:

1. Remove redundant features before training.
2. Understand the true dimensionality of your data.
3. Decide how many principal components to keep in PCA.

### RGB Color Model

Every color on your screen is a linear combination of Red, Green, and Blue:

$$\text{Color} = r \cdot \mathbf{R} + g \cdot \mathbf{G} + b \cdot \mathbf{B}$$

where $r, g, b \in [0, 255]$.

$\mathbf{R}$, $\mathbf{G}$, $\mathbf{B}$ are linearly independent vectors in "color space." Their span is the set of all displayable colors.

If one of these were dependent on the others (say Blue = 0.5·Red + 0.3·Green), we could not display as many colors.

### Neural Network Expressiveness

A layer with weight matrix $W$ maps inputs to outputs. The span of $W$'s column vectors determines what outputs are reachable:

- If all columns are independent → maximum expressiveness.
- If some columns are dependent → the layer has "dead" capacity.
- **Rank** of $W$ (Session 9) = number of independent columns = effective dimensionality of the output.

### Data Compression

If 100-dimensional data actually lies in a 10-dimensional subspace (span of 10 independent vectors), you can:

1. Find those 10 directions (PCA, Session 14).
2. Project all data onto them.
3. Store 10 numbers per data point instead of 100.
4. Achieve 10× compression with minimal information loss.

---

## Key Concepts Summary

| Concept | Definition | Key Test |
|---------|-----------|----------|
| Linear combination | $c_1\mathbf{v}_1 + \cdots + c_k\mathbf{v}_k$ | Can I reach $\mathbf{b}$? Solve the system. |
| Span | Set of all linear combinations | What's the dimension of the reachable space? |
| Linearly independent | Only trivial solution to $\sum c_i\mathbf{v}_i = \mathbf{0}$ | No vector is a combo of the others. |
| Linearly dependent | Nontrivial solution exists | At least one vector is redundant. |
| Max independent in $\mathbb{R}^n$ | $n$ vectors | More than $n$ → always dependent. |

---

## Common Mistakes

**Mistake 1: Confusing "not parallel" with "independent" for more than two vectors.**

Two vectors: not parallel ↔ independent. But three or more vectors can be pairwise non-parallel yet still dependent. Example: $(1,0)$, $(0,1)$, $(1,1)$ — no pair is parallel, but $(1,1) = 1(1,0) + 1(0,1)$.

**Mistake 2: Thinking independence depends on magnitude.**

$(1, 2)$ and $(100, 200)$ are dependent even though one is much larger. Dependence is about direction, not size.

**Mistake 3: Forgetting that span always includes the zero vector.**

Since you can always set all coefficients to zero: $\mathbf{0} \in \text{span}\{\mathbf{v}_1, \ldots, \mathbf{v}_k\}$ for any set of vectors.

**Mistake 4: Assuming more vectors = bigger span.**

Adding a dependent vector does not increase the span. $\text{span}\{(1,0), (2,0)\} = \text{span}\{(1,0)\}$ — still just the x-axis.

---

## Practice Problems

### Easy

1. Compute the linear combination: $2(1, 3) + (-1)(4, 2)$.

2. Is $(6, 9)$ a scalar multiple of $(2, 3)$? If so, what is the scalar?

3. Are $(1, 0, 0)$ and $(0, 1, 0)$ linearly independent?

4. What is span$\{(1, 0, 0)\}$? Describe it geometrically.

### Medium

5. Express $(7, 4)$ as a linear combination of $(1, 2)$ and $(3, 1)$. Find $c_1$ and $c_2$.

6. Are $(1, 2, 3)$, $(4, 5, 6)$, and $(7, 8, 9)$ linearly independent? (Hint: check if the third is a combination of the first two.)

7. What is span$\{(1, 1), (2, 2)\}$? How does it compare to span$\{(1, 1)\}$?

8. Can three vectors in $\mathbb{R}^2$ be linearly independent? Why or why not?

### Challenge

9. A dataset has three features: $\mathbf{f}_1 = (1, 0, 2, 1)$, $\mathbf{f}_2 = (0, 1, 1, 3)$, $\mathbf{f}_3 = (2, 1, 5, 5)$. Are these features independent? If not, which one is redundant and what is the dependence relationship?

10. A neural network layer has 4 neurons with weight vectors $\mathbf{w}_1 = (1, 0)$, $\mathbf{w}_2 = (0, 1)$, $\mathbf{w}_3 = (1, 1)$, $\mathbf{w}_4 = (2, -1)$. What is the effective dimensionality of this layer's output? Why are 4 neurons not giving 4-dimensional expressiveness?

---

## Solutions

### Easy

1. $2(1,3) + (-1)(4,2) = (2, 6) + (-4, -2) = (-2, 4)$

2. $(6, 9) = 3 \cdot (2, 3)$. Yes, scalar = 3.

3. $c_1(1,0,0) + c_2(0,1,0) = (0,0,0) \implies c_1 = c_2 = 0$. Yes, independent.

4. span$\{(1,0,0)\}$ = the x-axis in 3D = $\{(c, 0, 0) : c \in \mathbb{R}\}$.

### Medium

5. $c_1 + 3c_2 = 7$, $2c_1 + c_2 = 4$. From eq. 2: $c_2 = 4 - 2c_1$. Into eq. 1: $c_1 + 12 - 6c_1 = 7 \implies c_1 = 1$, $c_2 = 2$. Check: $1(1,2) + 2(3,1) = (7, 4)$ ✓

6. Check: $c_1(1,2,3) + c_2(4,5,6) = (7,8,9)$. System: $c_1 + 4c_2 = 7$, $2c_1 + 5c_2 = 8$, $3c_1 + 6c_2 = 9$. From first two: $c_1 = -1, c_2 = 2$. Check third: $3(-1) + 6(2) = 9$ ✓. So $(7,8,9) = -1(1,2,3) + 2(4,5,6)$. **Dependent.**

7. $(2, 2) = 2(1, 1)$, so span$\{(1,1), (2,2)\}$ = span$\{(1,1)\}$ = the line $y = x$. The second vector is redundant.

8. No. In $\mathbb{R}^2$, at most 2 vectors can be independent. Three vectors in a 2D space are always dependent.

### Challenge

9. Check: $\mathbf{f}_3 = c_1\mathbf{f}_1 + c_2\mathbf{f}_2$? Component equations: $c_1 = 2$, $c_2 = 1$. Verify: $2(1,0,2,1) + 1(0,1,1,3) = (2, 1, 5, 5)$ ✓. $\mathbf{f}_3$ is redundant. Dependence: $\mathbf{f}_3 = 2\mathbf{f}_1 + \mathbf{f}_2$. The dataset has true dimensionality 2, not 3.

10. The input is 2D ($\mathbb{R}^2$), so the weight vectors live in $\mathbb{R}^2$. At most 2 vectors can be independent. $\mathbf{w}_1$ and $\mathbf{w}_2$ are independent and span all of $\mathbb{R}^2$. $\mathbf{w}_3 = \mathbf{w}_1 + \mathbf{w}_2$ and $\mathbf{w}_4 = 2\mathbf{w}_1 - \mathbf{w}_2$ are just combinations. Effective dimensionality = 2. The extra neurons add redundancy, not expressiveness (in the linear case — nonlinear activations change this, which we'll see in Session 23).

---

## Reflection Questions

1. If you have a dataset with 500 features but only 20 are linearly independent, what does this tell you about the data?

2. Why can't you have 4 linearly independent vectors in $\mathbb{R}^3$? What would it mean physically?

3. How does the concept of span connect to the concept of "what a model can learn"?

4. If all weight vectors in a neural network layer were identical, what would happen to the layer's output?

---

## Homework

Complete all practice problems (check your work against the solutions).

**Coding lab:** Complete the Session 5 Python lab (provided separately).

**Watch:** "Essence of Linear Algebra — Chapter 2: Linear Combinations, Span, Basis" by 3Blue1Brown.

**Prepare for next session:** Basis, Dimension, Coordinate Systems, Change of Basis.
