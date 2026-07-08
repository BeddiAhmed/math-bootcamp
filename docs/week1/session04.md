# Lecture 4 — Vectors in Practice: Norms, NumPy, and Review

| 📅 Date | June 11, 2026 |
|---------|--------------|

## Lecture 4: Norms, Distance Metrics, NumPy Fluency, and Week 1 Review

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 1

**Session:** 4 of 24

**Duration:** 90 Minutes

**Prerequisites:** Sessions 1–3 (Vectors, Dot Product, Cross Product)

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Define and compute L1, L2, and L∞ norms

✓ Explain the geometric meaning of each norm (what "distance" looks like under each)

✓ Normalize a vector to unit length under any norm

✓ Connect norms to regularization in machine learning (L1 → Lasso, L2 → Ridge)

✓ Use NumPy fluently for all vector operations covered in Week 1

✓ Choose the right distance metric for a given problem

✓ Pass the Week 1 Review Quiz

---

## Why Are We Learning This?

Sessions 1–3 taught the operations: addition, dot product, cross product, magnitude.

But we only used one definition of "magnitude" — the Euclidean norm (L2). In practice, there are many ways to measure the size of a vector, and the choice matters enormously.

> **The norm you choose changes what "close" means, what "big" means, and what your model learns.**

| Situation | Which norm | Why |
|-----------|-----------|-----|
| Want your model to ignore irrelevant features entirely | L1 | Drives weights to exactly zero (sparsity) |
| Want your model to keep all features but shrink large weights | L2 | Penalizes large values quadratically |
| Care about the single worst error | L∞ | Focuses on the maximum component |
| Measuring distance on a city grid | L1 | You can only move along streets |
| Measuring straight-line distance | L2 | Shortest path through open space |

This session also shifts from math-on-paper to math-in-code. Every concept from Week 1 becomes a NumPy operation.

---

## Part 1: The Lp Norm Family

### General Definition

For a vector $\mathbf{v} = (v_1, v_2, \ldots, v_n)$, the **Lp norm** is:

$$\|\mathbf{v}\|_p = \left( |v_1|^p + |v_2|^p + \cdots + |v_n|^p \right)^{1/p}$$

Different values of $p$ give different norms, each with its own geometric and practical meaning.

---

### L2 Norm (Euclidean Norm) — The Default

$$\|\mathbf{v}\|_2 = \sqrt{v_1^2 + v_2^2 + \cdots + v_n^2}$$

This is what we've been using since Session 1. It measures the **straight-line distance** from the origin to the point.

**Example:**

$$\mathbf{v} = (3, 4)$$

$$\|\mathbf{v}\|_2 = \sqrt{9 + 16} = \sqrt{25} = 5$$

**Properties:**
- Rotationally invariant — rotating a vector doesn't change its L2 norm.
- Smooth and differentiable everywhere (except at the origin).
- Connected to the Pythagorean theorem and Euclidean distance.

---

### L1 Norm (Manhattan Norm / Taxicab Norm)

$$\|\mathbf{v}\|_1 = |v_1| + |v_2| + \cdots + |v_n|$$

Sum of the **absolute values** of all components. Named "Manhattan" because it measures distance as if you can only travel along grid lines (like city blocks).

**Example:**

$$\mathbf{v} = (3, 4)$$

$$\|\mathbf{v}\|_1 = |3| + |4| = 7$$

To walk from the origin to $(3, 4)$ on a grid, you walk 3 blocks east and 4 blocks north = 7 blocks total.

**Example with negatives:**

$$\mathbf{v} = (-2, 5, -1)$$

$$\|\mathbf{v}\|_1 = |-2| + |5| + |-1| = 2 + 5 + 1 = 8$$

---

### L∞ Norm (Max Norm / Chebyshev Norm)

$$\|\mathbf{v}\|_\infty = \max(|v_1|, |v_2|, \ldots, |v_n|)$$

The **largest absolute component**. Named "Chebyshev" because it measures how far you need to go in your worst-case dimension.

**Example:**

$$\mathbf{v} = (3, 4)$$

$$\|\mathbf{v}\|_\infty = \max(3, 4) = 4$$

**Example:**

$$\mathbf{v} = (-7, 2, 5)$$

$$\|\mathbf{v}\|_\infty = \max(7, 2, 5) = 7$$

**Intuition:** In chess, the king can move one square in any direction (including diagonal). The number of moves for a king to get from one square to another is the Chebyshev distance.

---

### Comparison: Same Vector, Three Norms

$$\mathbf{v} = (3, -4, 1)$$

| Norm | Formula | Result |
|------|---------|--------|
| L1 | $\|3\| + \|-4\| + \|1\|$ | **8** |
| L2 | $\sqrt{9 + 16 + 1}$ | **√26 ≈ 5.10** |
| L∞ | $\max(3, 4, 1)$ | **4** |

The ordering is always: $\|\mathbf{v}\|_\infty \leq \|\mathbf{v}\|_2 \leq \|\mathbf{v}\|_1$ (for any vector).

---

## Part 2: Geometric Interpretation — Unit Balls

The **unit ball** for a norm is the set of all vectors with norm ≤ 1. Its shape reveals what the norm "thinks" distance looks like.

| Norm | Unit ball shape (2D) | Description |
|------|---------------------|-------------|
| L1 | Diamond (rotated square) | Points where $\|x\| + \|y\| \leq 1$ |
| L2 | Circle | Points where $\sqrt{x^2 + y^2} \leq 1$ |
| L∞ | Square (axis-aligned) | Points where $\max(\|x\|, \|y\|) \leq 1$ |

**Why this matters for ML:** When you add a regularization penalty to a loss function, you're constraining the weight vector to stay inside a norm ball. The shape of that ball determines which weights get pushed to zero.

- **L1 ball (diamond):** The corners of the diamond lie on the axes. The optimization solution is more likely to land at a corner, which means some weights are exactly zero → **feature selection** (sparsity).
- **L2 ball (circle):** No corners. The solution smoothly shrinks all weights → **weight decay** (no sparsity).

This geometric insight is one of the most important ideas in all of machine learning.

---

## Part 3: Normalization

### Unit Vectors

A **unit vector** has norm equal to 1. To normalize a vector (make it unit length):

$$\hat{\mathbf{v}} = \frac{\mathbf{v}}{\|\mathbf{v}\|}$$

**Example (L2 normalization):**

$$\mathbf{v} = (3, 4), \quad \|\mathbf{v}\|_2 = 5$$

$$\hat{\mathbf{v}} = \left(\frac{3}{5}, \frac{4}{5}\right) = (0.6, 0.8)$$

**Verify:** $\sqrt{0.36 + 0.64} = \sqrt{1} = 1$ ✓

### Why Normalize?

| Application | Why normalization helps |
|------------|----------------------|
| Cosine similarity | Already implicitly normalizes (divides by norms) |
| Neural networks | Prevents features with large ranges from dominating |
| Gradient descent | Keeps gradient magnitudes comparable across dimensions |
| k-NN classification | Without normalization, the feature with the largest range controls the distance |
| Word embeddings | Comparing direction rather than magnitude |

### L1 Normalization

Divide by the L1 norm so components sum to 1 (in absolute value):

$$\mathbf{v} = (2, 3, 5), \quad \|\mathbf{v}\|_1 = 10$$

$$\hat{\mathbf{v}}_{L1} = (0.2, 0.3, 0.5)$$

This creates a **probability-like** distribution. Used in: softmax alternatives, histogram normalization, topic model outputs.

---

## Part 4: Distance Metrics

Every norm induces a **distance metric** between two points:

$$d_p(\mathbf{a}, \mathbf{b}) = \|\mathbf{a} - \mathbf{b}\|_p$$

### Manhattan Distance (L1)

$$d_1(\mathbf{a}, \mathbf{b}) = |a_1 - b_1| + |a_2 - b_2| + \cdots$$

**Example:** Distance from $(1, 2)$ to $(4, 6)$:

$$|4-1| + |6-2| = 3 + 4 = 7$$

### Euclidean Distance (L2)

$$d_2(\mathbf{a}, \mathbf{b}) = \sqrt{(a_1-b_1)^2 + (a_2-b_2)^2 + \cdots}$$

**Example:** Distance from $(1, 2)$ to $(4, 6)$:

$$\sqrt{9 + 16} = 5$$

### Chebyshev Distance (L∞)

$$d_\infty(\mathbf{a}, \mathbf{b}) = \max(|a_1-b_1|, |a_2-b_2|, \ldots)$$

**Example:** Distance from $(1, 2)$ to $(4, 6)$:

$$\max(3, 4) = 4$$

### When to Use Which

| Metric | Best for |
|--------|---------|
| L1 (Manhattan) | Sparse data, high-dimensional spaces, robust to outliers |
| L2 (Euclidean) | General purpose, when rotation invariance matters |
| L∞ (Chebyshev) | When the worst-case dimension matters, quality control |
| Cosine distance | When direction matters more than magnitude (text, embeddings) |

**Important:** In high-dimensional spaces (100+ dimensions), L1 distance often works better than L2. This is called the **curse of dimensionality** — Euclidean distances become less meaningful as dimensions grow.

---

## Part 5: Norms in Machine Learning

### Loss Functions

| Loss function | Norm used | Formula | Behavior |
|--------------|-----------|---------|----------|
| Mean Squared Error (MSE) | L2² | $\frac{1}{n}\sum(y_i - \hat{y}_i)^2$ | Penalizes large errors heavily |
| Mean Absolute Error (MAE) | L1 | $\frac{1}{n}\sum\|y_i - \hat{y}_i\|$ | Treats all errors proportionally |
| Max Error | L∞ | $\max\|y_i - \hat{y}_i\|$ | Cares only about the worst prediction |

### Regularization

Regularization adds a penalty term to the loss function to prevent overfitting:

$$\text{Total Loss} = \text{Data Loss} + \lambda \cdot \text{Penalty}(\mathbf{w})$$

| Method | Penalty | Effect on weights | Sparsity? |
|--------|---------|------------------|-----------|
| **L1 (Lasso)** | $\lambda \|\mathbf{w}\|_1$ | Drives small weights to exactly 0 | Yes — automatic feature selection |
| **L2 (Ridge)** | $\lambda \|\mathbf{w}\|_2^2$ | Shrinks all weights toward 0 | No — keeps all features |
| **Elastic Net** | $\alpha \|\mathbf{w}\|_1 + (1-\alpha) \|\mathbf{w}\|_2^2$ | Combination of both | Partial |

**$\lambda$** controls regularization strength: larger $\lambda$ = more penalty = simpler model.

### Why L1 Produces Sparsity (Geometric Intuition)

Imagine a 2D problem with two weights $w_1, w_2$.

The data loss creates elliptical contours (regions of equal loss). The regularization ball is the constraint region.

The optimal solution is where the loss contours first touch the constraint ball.

- **L2 ball (circle):** The contour can touch anywhere on the smooth circle. Both weights are typically nonzero.
- **L1 ball (diamond):** The contour is much more likely to touch at a corner of the diamond. Corners lie on the axes, where one weight is exactly zero.

This is why L1 regularization performs **feature selection** — it automatically identifies which features are irrelevant and sets their weights to zero.

---

## Part 6: NumPy Fluency — Week 1 Operations

This section maps every concept from Week 1 to its NumPy implementation.

### Vector Creation

```python
import numpy as np

# From a list
v = np.array([1, 2, 3])

# Zeros, ones, ranges
z = np.zeros(5)           # [0, 0, 0, 0, 0]
o = np.ones(3)            # [1, 1, 1]
r = np.arange(0, 10, 2)   # [0, 2, 4, 6, 8]
s = np.linspace(0, 1, 5)  # [0, 0.25, 0.5, 0.75, 1.0]

# Random
u = np.random.randn(4)    # 4 random values from normal distribution
```

### Basic Operations (Session 1)

```python
u = np.array([3, 4])
v = np.array([1, 2])

u + v        # [4, 6]     — vector addition
u - v        # [2, 2]     — vector subtraction
3 * u        # [9, 12]    — scalar multiplication
```

### Norms (Session 4)

```python
v = np.array([3, -4, 1])

np.linalg.norm(v)         # L2 norm (default): 5.099
np.linalg.norm(v, ord=1)  # L1 norm: 8
np.linalg.norm(v, ord=2)  # L2 norm: 5.099
np.linalg.norm(v, ord=np.inf)  # L∞ norm: 4
```

### Dot Product (Session 2)

```python
np.dot(u, v)    # or u @ v
```

### Cross Product (Session 3)

```python
np.cross(u3d, v3d)
```

### Normalization

```python
v_unit = v / np.linalg.norm(v)  # L2 unit vector
```

### Distance

```python
d = np.linalg.norm(a - b)        # Euclidean distance
d1 = np.sum(np.abs(a - b))        # Manhattan distance
dinf = np.max(np.abs(a - b))      # Chebyshev distance
```

### Cosine Similarity

```python
cos_sim = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
```

### Angle Between Vectors

```python
cos_theta = np.clip(cos_sim, -1, 1)
angle_deg = np.degrees(np.arccos(cos_theta))
```

### Projection

```python
proj = (np.dot(u, v) / np.dot(v, v)) * v
```

---

## Key Concepts Summary

| Concept | Formula | NumPy |
|---------|---------|-------|
| L1 norm | $\sum \|v_i\|$ | `np.linalg.norm(v, ord=1)` |
| L2 norm | $\sqrt{\sum v_i^2}$ | `np.linalg.norm(v)` |
| L∞ norm | $\max \|v_i\|$ | `np.linalg.norm(v, ord=np.inf)` |
| Normalize | $\hat{v} = v / \|v\|$ | `v / np.linalg.norm(v)` |
| L1 distance | $\sum \|a_i - b_i\|$ | `np.sum(np.abs(a - b))` |
| L1 regularization | Drives weights to 0 | Sparsity / feature selection |
| L2 regularization | Shrinks all weights | Weight decay / stability |

---

## Common Mistakes

**Mistake 1: Confusing L2 norm with L2 squared.**

In regularization, Ridge regression uses $\|\mathbf{w}\|_2^2$ (the **squared** L2 norm), not $\|\mathbf{w}\|_2$. The square makes the derivative simpler: $\frac{d}{dw_i}\|\mathbf{w}\|_2^2 = 2w_i$ (linear), whereas $\frac{d}{dw_i}\|\mathbf{w}\|_2$ involves a square root.

**Mistake 2: Thinking L1 regularization is always better because it does feature selection.**

L1 is better when you genuinely have irrelevant features. L2 is better when all features contribute and you just want to prevent large weights. In practice, try both (or use Elastic Net).

**Mistake 3: Not normalizing features before computing distances.**

If feature A ranges from 0–1 and feature B ranges from 0–10,000, the distance will be dominated by feature B regardless of which norm you use. Always normalize or standardize your features first.

**Mistake 4: Using Euclidean distance in very high dimensions.**

In 100+ dimensions, all pairwise Euclidean distances tend to converge to similar values, making nearest-neighbor methods unreliable. L1 distance or cosine similarity often works better.

---

## Practice Problems

### Easy

1. Compute the L1, L2, and L∞ norms of $\mathbf{v} = (1, -2, 3, -4)$.

2. Normalize $\mathbf{v} = (6, 8)$ to a unit vector (L2).

3. Compute the Manhattan distance between $(1, 3, 5)$ and $(4, 1, 2)$.

4. Which is larger for any vector: the L1 norm or the L∞ norm? Why?

### Medium

5. A model has weight vector $\mathbf{w} = (0.5, -1.2, 0.01, 3.0, -0.03)$. Compute the L1 and L2 regularization penalties. Which weights would L1 regularization likely drive to zero first?

6. Two documents are represented as vectors: $\mathbf{a} = (3, 0, 0, 2)$ and $\mathbf{b} = (1, 0, 0, 1)$. Compute the Euclidean distance, Manhattan distance, and cosine similarity. Which metric best captures that these documents cover similar topics?

7. Normalize $\mathbf{v} = (2, 3, 5)$ under the L1 norm. What do the resulting components sum to?

### Challenge

8. In a 2D weight space, the L1 constraint region is $|w_1| + |w_2| \leq 1$ and the L2 constraint region is $w_1^2 + w_2^2 \leq 1$. A loss function has its minimum at $(0.3, 0.8)$. Sketch or reason about where the constrained optimum would be for each. Which one is more likely to produce $w_1 = 0$?

9. You have a dataset with 1000 features. After training with L1 regularization, only 47 weights are nonzero. What does this tell you about the dataset? How would you use this information?

---

## Solutions

### Easy

1. L1: $1 + 2 + 3 + 4 = 10$. L2: $\sqrt{1+4+9+16} = \sqrt{30} \approx 5.48$. L∞: $\max(1,2,3,4) = 4$.

2. $\|\mathbf{v}\|_2 = \sqrt{36+64} = 10$. Unit vector: $(0.6, 0.8)$.

3. $|4-1| + |1-3| + |2-5| = 3 + 2 + 3 = 8$.

4. L1 is always ≥ L∞. The sum of absolute values is always at least as large as the maximum absolute value.

### Medium

5. L1: $0.5 + 1.2 + 0.01 + 3.0 + 0.03 = 4.74$. L2²: $0.25 + 1.44 + 0.0001 + 9.0 + 0.0009 = 10.691$. L1 would drive $w_3 = 0.01$ and $w_5 = -0.03$ to zero first (smallest absolute values).

6. Euclidean: $\sqrt{(3-1)^2 + 0 + 0 + (2-1)^2} = \sqrt{5} \approx 2.24$. Manhattan: $2 + 0 + 0 + 1 = 3$. Cosine similarity: $\frac{3+0+0+2}{\sqrt{13}\sqrt{2}} = \frac{5}{\sqrt{26}} \approx 0.98$. Cosine similarity best captures topical similarity — both vectors are nearly parallel despite different magnitudes.

7. $\|\mathbf{v}\|_1 = 10$. Normalized: $(0.2, 0.3, 0.5)$. Components sum to 1.0.

### Challenge

8. The L1 diamond's nearest corner to $(0.3, 0.8)$ is $(0, 1)$, so the L1-constrained optimum would be at or near $(0, 1)$ — L1 is more likely to produce $w_1 = 0$. The L2 circle has no corners, so the constrained optimum would be at roughly $(0.35, 0.94)$ — both weights remain nonzero.

9. The dataset has ~1000 features but only 47 are meaningful. The other 953 features are noise or irrelevant. You could reduce the feature set to those 47, which would speed up training, reduce overfitting, and improve interpretability. This is one of the most practical uses of L1 regularization.

---

## Week 1 Review Quiz

**Instructions:** Complete without notes first. Then check your work. Score: /20.

### Section A: Concepts (1 point each)

**Q1.** What is the difference between a scalar and a vector?

**Q2.** The dot product of two perpendicular vectors is \_\_\_\_\_.

**Q3.** The cross product of two parallel vectors is \_\_\_\_\_.

**Q4.** True or false: The cross product of two vectors returns a scalar.

**Q5.** The L1 norm of $(2, -3, 1)$ is \_\_\_\_\_.

### Section B: Computation (2 points each)

**Q6.** Compute: $(3, 5, -1) + (2, -4, 6)$

**Q7.** Compute the dot product: $(1, 2, 3) \cdot (4, -1, 2)$

**Q8.** Compute the cross product: $(1, 0, 0) \times (0, 0, 1)$

**Q9.** Find the cosine similarity between $(1, 1)$ and $(1, 0)$.

**Q10.** Project $\mathbf{u} = (6, 2)$ onto $\mathbf{v} = (3, 0)$. What is the result?

### Section C: Application (3 points each)

**Q11.** A plane passes through $(2, 0, 0)$, $(0, 4, 0)$, and $(0, 0, 3)$. Find its equation.

**Q12.** A neural network has learned weights $\mathbf{w} = (0.8, -0.3, 0.1, 0.9)$. An input arrives: $\mathbf{x} = (1, 0, 1, 1)$. Compute $\mathbf{w} \cdot \mathbf{x}$. If the neuron fires when $\mathbf{w} \cdot \mathbf{x} + b > 0$ with $b = -1$, does it fire?

---

### Quiz Answer Key

**A1.** A scalar has magnitude only; a vector has magnitude and direction.

**A2.** 0

**A3.** The zero vector $\mathbf{0}$

**A4.** False — it returns a vector (in 3D).

**A5.** $|2| + |-3| + |1| = 6$

**A6.** $(5, 1, 5)$

**A7.** $4 + (-2) + 6 = 8$

**A8.** $\hat{i} \times \hat{k}$: i-comp: $(0)(1)-(0)(0) = 0$, j-comp: $-[(1)(1)-(0)(0)] = -1$, k-comp: $(1)(0)-(0)(0) = 0$. Answer: $(0, -1, 0)$.

**A9.** Dot product: $1$. $\|\mathbf{u}\| = \sqrt{2}$, $\|\mathbf{v}\| = 1$. Cosine sim $= 1/\sqrt{2} \approx 0.707$.

**A10.** $\text{proj} = \frac{(6)(3)+(2)(0)}{(3)^2+(0)^2} \cdot (3, 0) = \frac{18}{9} \cdot (3, 0) = (6, 0)$.

**A11.** $\overrightarrow{AB} = (-2,4,0)$, $\overrightarrow{AC} = (-2,0,3)$. Normal: $\overrightarrow{AB} \times \overrightarrow{AC} = (12, 6, 8)$. Simplify: $(6, 3, 4)$. Using point $(2,0,0)$: $6(x-2)+3y+4z = 0 \Rightarrow 6x + 3y + 4z = 12$.

**A12.** $\mathbf{w} \cdot \mathbf{x} = 0.8 + 0 + 0.1 + 0.9 = 1.8$. With bias: $1.8 + (-1) = 0.8 > 0$. Yes, the neuron fires.

---

## Reflection Questions

1. If you increase the number of dimensions from 2 to 1000, which distance metric degrades the most? Why?

2. A company wants to predict house prices using 50 features (square footage, number of rooms, distance to school, …). They suspect only ~10 features actually matter. Which regularization should they try first?

3. Why is the L2 norm called "Euclidean"? What historical connection does it have?

4. Can you think of a real-world situation where L∞ (worst-case) distance matters more than L2 (average) distance?

---

## Homework

Complete all practice problems and the Review Quiz.

**Coding lab:** Complete the Session 4 Python lab (provided separately). Focus on the regularization visualization.

**Watch:** "Regularization in 5 Minutes" by StatQuest (both L1 and L2 videos).

**Look ahead:** Week 2 begins with Linear Combinations, Span, and Linear Independence — the foundations of vector spaces.
