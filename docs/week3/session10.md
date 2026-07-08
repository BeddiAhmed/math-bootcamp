# Lecture 10 — Linear Transformations

| 📅 Date | June 23, 2026 |
|---------|--------------|

## Lecture 10: Linear Transformations — Rotations, Reflections, Scaling, Shearing, and Applications

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 3

**Session:** 10 of 24

**Duration:** 90 Minutes

**Prerequisites:** Sessions 7–9 (Matrices, Gaussian Elimination, Rank)

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Define what makes a transformation "linear"

✓ Determine the matrix of any linear transformation

✓ Compute and visualize rotations, reflections, scaling, shearing, and projections

✓ Compose multiple transformations via matrix multiplication

✓ Explain how linear transformations power computer graphics, neural networks, and soccer analytics

---

## Why Are We Learning This?

In Session 7, we learned that multiplying a matrix by a vector produces a new vector: $A\mathbf{x} = \mathbf{y}$. This session reframes that operation geometrically: **every matrix defines a function that transforms the entire space**. The matrix stretches, rotates, reflects, or shears the coordinate grid, and every point moves according to the same rule.

This reframing is the single most important conceptual shift in linear algebra. Once you see matrices as transformations, everything from neural networks to 3D rendering to data compression becomes geometric.

| Application | Transformation |
|-------------|---------------|
| 3D game rendering | Rotation, scaling, projection matrices |
| Neural network layer (pre-activation) | $\mathbf{y} = W\mathbf{x}$ is a linear transformation |
| Image resizing | Scaling matrix |
| ⚽ Pitch normalization | Scaling (different stadium sizes → standard coordinates) |
| ⚽ Half-time side switch | Reflection (flip coordinates when teams change ends) |
| ⚽ Formation analysis | Rotation + scaling to compare tactical shapes |
| ⚽ Broadcast camera → pitch | Projection (3D camera view → 2D pitch coordinates) |

---

## Connection to the Big Picture

| Concept | Where It Appears Later |
|---------|----------------------|
| Rotation matrices | Computer graphics (Session 10), eigenvectors of symmetric matrices |
| Scaling | Image processing, PCA variance scaling (Session 14) |
| Composition | Multi-layer neural networks (Session 23), animation pipelines |
| Projection | Dimensionality reduction (Session 14), least squares (Session 12) |
| Determinant as area factor | Invertibility (Session 11) |
| $T(\mathbf{e}_i)$ = column $i$ | The fundamental bridge between transformations and matrices |

---

## Part 1: What Is a Linear Transformation?

### Definition

A function $T: \mathbb{R}^n \to \mathbb{R}^m$ is a **linear transformation** if it satisfies two properties for all vectors $\mathbf{u}, \mathbf{v}$ and all scalars $c$:

1. **Additivity:** $T(\mathbf{u} + \mathbf{v}) = T(\mathbf{u}) + T(\mathbf{v})$
2. **Homogeneity:** $T(c\mathbf{u}) = c \cdot T(\mathbf{u})$

These two properties together mean:

$$T(c_1\mathbf{u} + c_2\mathbf{v}) = c_1 T(\mathbf{u}) + c_2 T(\mathbf{v})$$

### What This Means Geometrically

Linear transformations preserve:

- **The origin** — it stays fixed: $T(\mathbf{0}) = \mathbf{0}$
- **Straight lines** — lines map to lines, never to curves
- **Parallelism** — parallel lines stay parallel
- **Ratios of distances** along any line

They do NOT necessarily preserve lengths, angles, or areas.

### The Fundamental Theorem

> **Every linear transformation from $\mathbb{R}^n$ to $\mathbb{R}^m$ can be represented by an $m \times n$ matrix.**

Conversely, every matrix multiplication $\mathbf{x} \mapsto A\mathbf{x}$ is a linear transformation.

*Matrices and linear transformations are the same thing, seen from different angles.*

### Finding the Matrix

If $T$ is linear, its matrix is found by seeing what $T$ does to the standard basis vectors:

$$A = [T(\mathbf{e}_1) \mid T(\mathbf{e}_2) \mid \cdots \mid T(\mathbf{e}_n)]$$

The columns of $A$ are the images of the basis vectors. This is one of the most useful facts in linear algebra.

### Example 1: Finding the Matrix

$T(x, y) = (2x + y, x - y)$. Find the matrix.

$$T(\mathbf{e}_1) = T(1, 0) = (2, 1)$$

$$T(\mathbf{e}_2) = T(0, 1) = (1, -1)$$

$$A = \begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}$$

**Verify:** $A\begin{pmatrix} 3 \\ -2 \end{pmatrix} = \begin{pmatrix} 4 \\ 5 \end{pmatrix} = T(3, -2)$ ✓

### What Is NOT Linear

**Translation:** $T(x, y) = (x + 1, y)$ is NOT linear because $T(\mathbf{0}) = (1, 0) \neq \mathbf{0}$.

**Squaring:** $T(x, y) = (x^2, y)$ is NOT linear because $T(2\mathbf{e}_1) = (4, 0) \neq 2T(\mathbf{e}_1) = (2, 0)$.

---

## Part 2: The Zoo of 2D Linear Transformations

### 2.1 Scaling

Stretches or compresses along the coordinate axes:

$$S = \begin{pmatrix} s_x & 0 \\ 0 & s_y \end{pmatrix}$$

| Scalar values | Effect |
|--------------|--------|
| $s_x > 1$ | Stretch horizontally |
| $0 < s_x < 1$ | Compress horizontally |
| $s_x < 0$ | Flip + stretch horizontally |
| $s_x = s_y$ | Uniform scaling (preserves shape) |

$\det(S) = s_x \cdot s_y$ — the area scale factor.

### ⚽ FIFA Application: Pitch Normalization

FIFA allows pitches between 100–110m × 64–75m. Analysts **scale** all tracking data to a standard 105×68 pitch:

$$S_{\text{norm}} = \begin{pmatrix} 105/100 & 0 \\ 0 & 68/64 \end{pmatrix} = \begin{pmatrix} 1.05 & 0 \\ 0 & 1.0625 \end{pmatrix}$$

Without this, comparing heatmaps across stadiums is misleading.

---

### 2.2 Rotation

Rotates every point by angle $\theta$ counter-clockwise around the origin:

$$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$$

**Key properties:**

- $\det(R) = 1$ — area preserved
- $R^{-1} = R^T = R(-\theta)$ — orthogonal matrix
- $R(\alpha)R(\beta) = R(\alpha + \beta)$ — rotations compose by adding angles

### Common Rotations

| Angle | Matrix |
|-------|--------|
| 90° | $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ |
| 180° | $\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$ |
| 270° (or −90°) | $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ |

### ⚽ FIFA Application: Attack Direction Normalization

Teams attack in different directions each half. Analysts rotate all second-half data by 180° so that the team always attacks left-to-right:

$$R_{180} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$$

Applied to positions relative to the pitch center: $\mathbf{p}_{\text{corrected}} = R_{180}(\mathbf{p} - \mathbf{c}) + \mathbf{c}$ where $\mathbf{c} = (52.5, 34)$.

---

### 2.3 Reflection

Flips across a line through the origin. All reflections have $\det = -1$ (they reverse orientation).

| Reflection across | Matrix |
|-------------------|--------|
| x-axis | $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ |
| y-axis | $\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$ |
| $y = x$ | $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ |
| Line at angle $\theta$ | $\begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$ |

### ⚽ FIFA Application: Mirroring Formations

Analysts mirror formations across the pitch centerline to compare left-wing vs right-wing patterns. This reflection also **doubles training data** for ML models — a goal scored from the left is just a reflection of one from the right.

---

### 2.4 Shearing

Tilts one axis while keeping the other fixed:

$$\text{Shear}_x = \begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix}, \quad \text{Shear}_y = \begin{pmatrix} 1 & 0 \\ k & 1 \end{pmatrix}$$

$\det = 1$ — area is preserved, but angles are distorted. Think: italic text, parallax scrolling.

### ⚽ FIFA Application: Tactical Shape Shifts

When a team overloads one flank, the formation undergoes a shear-like transformation. The midfield line shifts laterally while the back line stays put — a shear with $\det = 1$ (same coverage area, redistributed shape).

---

### 2.5 Projection

Projects onto a line or subspace, collapsing one dimension:

$$\text{Proj onto x-axis} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$$

$\det = 0$ — a dimension is destroyed. Projections are **NOT invertible** (information is permanently lost). This is what happens when a 3D camera view is flattened to a 2D broadcast image.

---

## Part 3: Composition of Transformations

### The Key Rule

Applying $B$ first, then $A$, is the same as applying the single matrix $AB$:

$$A(B\mathbf{x}) = (AB)\mathbf{x}$$

**Order matters:** $AB \neq BA$ in general. "Rotate then scale" produces a different result than "scale then rotate."

### The Graphics Pipeline

In 3D rendering, every vertex passes through a chain of transformations:

$$\mathbf{v}_{\text{screen}} = P \cdot V \cdot M \cdot \mathbf{v}_{\text{model}}$$

| Matrix | Name | Purpose |
|--------|------|---------|
| $M$ | Model | Place object in the world (scale, rotate, translate) |
| $V$ | View | Camera position and orientation |
| $P$ | Projection | 3D → 2D perspective flattening |

Applied right-to-left: Model first, then View, then Projection.

### ⚽ FIFA Application: Formation Transformation Pipeline

A team's tactical shift can be modeled as a composition of transformations:

1. **Compact** (scaling) — shrink shape for high press ($\det < 1$, less area)
2. **Overload** (shearing) — shift players left or right ($\det = 1$, same area)
3. **Rotate attack** (rotation) — change the angle of approach ($\det = 1$, same area)

The combined transformation $T = R \cdot \text{Shear} \cdot S$ produces the full tactical picture. The determinant of $T$ tells you how the team's covered area changed overall.

---

## Part 4: The Determinant as Transformation Classifier

The determinant encodes what the transformation does to area and orientation in a single number:

| $\det(A)$ | Effect on area | Effect on orientation |
|-----------|---------------|----------------------|
| $> 1$ | Expands area | Preserves |
| $= 1$ | Preserves area (rotation, shear) | Preserves |
| $0 < \det < 1$ | Shrinks area | Preserves |
| $= 0$ | Collapses to lower dimension | Destroyed |
| $< 0$ | Scales area by $|\det|$ | Flipped (reflection) |

---

## Part 5: Linear Transformations in Neural Networks

A single dense layer (before the activation function) computes:

$$\mathbf{y} = W\mathbf{x}$$

This is a linear transformation of the input. The weight matrix $W$ stretches and rotates the input space. The nonlinear activation ($\text{ReLU}$, $\sigma$) then warps the space further — without this nonlinearity, stacking layers would just produce another linear transformation ($W_2 W_1 = W_{\text{combined}}$) and deep networks would be no better than shallow ones.

### The Role of Each Layer

Each layer applies a linear transformation then a nonlinear "bend." Through many layers, the network learns to transform data from its original representation into one where the classification boundary is a simple hyperplane.

---

## Part 6: Inverse Transformations

If $\det(A) \neq 0$, the transformation can be undone by $A^{-1}$:

$$A^{-1}(A\mathbf{x}) = \mathbf{x}$$

Rotation by $\theta$ → undo by rotating $-\theta$. Scale by 2 → undo by scaling $\frac{1}{2}$.

Projections ($\det = 0$) are **NOT** invertible. The transformation collapses a dimension — that information is gone forever. This is why a photograph cannot be "un-projected" back to full 3D without additional information.

---

## Key Concepts Summary

| Concept | Matrix | det | Preserves |
|---------|--------|-----|-----------|
| Scaling | $\text{diag}(s_x, s_y)$ | $s_x s_y$ | Axis alignment |
| Rotation by $\theta$ | $\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ | $1$ | Lengths, angles, area |
| Reflection | Various | $-1$ | Lengths, angles (flips orientation) |
| Shear | $\begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix}$ | $1$ | Area (distorts angles) |
| Projection | $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ | $0$ | Nothing — collapses dimension |
| Composition | $AB$ | $\det(A)\det(B)$ | Depends on components |

**Finding any transformation's matrix:** $A = [T(\mathbf{e}_1) \mid T(\mathbf{e}_2)]$ — apply $T$ to each basis vector and use the results as columns.

---

## Common Mistakes

**Mistake 1: Confusing the order of composition.**

$AB\mathbf{x}$ means apply $B$ first, then $A$. The matrix written on the LEFT acts LAST. This catches many students off guard.

**Mistake 2: Assuming all transformations are linear.**

Translation ($\mathbf{x} \mapsto \mathbf{x} + \mathbf{b}$) is NOT linear because $T(\mathbf{0}) \neq \mathbf{0}$. (In computer graphics, this is handled by using homogeneous coordinates.)

**Mistake 3: Thinking $AB = BA$ for transformations.**

Rotate then scale ≠ scale then rotate. Always check the order.

**Mistake 4: Forgetting that projections lose information.**

$\det = 0$ means the transformation is not invertible. You cannot recover $\mathbf{x}$ from $A\mathbf{x}$ when $A$ is singular.

---

## Practice Problems

### Easy

1. What is the matrix for scaling $x$ by 3 and $y$ by 2?

2. What is the matrix for rotation by 90° counter-clockwise?

3. Is $T(x, y) = (x^2, y)$ a linear transformation? Why or why not?

4. What is $\det$ of any rotation matrix? Any reflection matrix?

### Medium

5. Find the matrix for $T(x, y) = (3x - y, 2x + 4y)$ by computing $T(\mathbf{e}_1)$ and $T(\mathbf{e}_2)$.

6. Compose: first reflect across the x-axis, then rotate 90°. What single matrix results?

7. A transformation maps $(1, 0) \to (3, 1)$ and $(0, 1) \to (-1, 2)$. Write the matrix. Is it invertible?

8. ⚽ A stadium has a 110m × 75m pitch. Write the scaling matrix to normalize to standard 105×68.

### Challenge

9. ⚽ A team's base 4-3-3 formation is compacted by $S = \text{diag}(0.7, 0.8)$ (high press), then sheared by $\begin{pmatrix} 1 & -0.3 \\ 0 & 1 \end{pmatrix}$ (overload left). Compute the combined transformation matrix $T = \text{Shear} \cdot S$. What is $\det(T)$? Has the team's covered area changed?

10. A neural network applies $W_1$ then $W_2$ (ignoring activations). A student says "that's the same as one layer with $W = W_1 + W_2$." Explain why they're wrong and give the correct combined matrix.

---

## Solutions

1. $\begin{pmatrix} 3 & 0 \\ 0 & 2 \end{pmatrix}$

2. $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$

3. No. $T(2, 0) = (4, 0)$ but $2T(1, 0) = 2(1, 0) = (2, 0)$. Squaring breaks homogeneity.

4. Rotation: $\det = 1$ always. Reflection: $\det = -1$ always.

5. $T(\mathbf{e}_1) = (3, 2)$, $T(\mathbf{e}_2) = (-1, 4)$. Matrix: $\begin{pmatrix} 3 & -1 \\ 2 & 4 \end{pmatrix}$.

6. $R_{90} F_x = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. This is reflection across $y = x$.

7. $A = \begin{pmatrix} 3 & -1 \\ 1 & 2 \end{pmatrix}$. $\det = 6 - (-1) = 7 \neq 0$. Yes, invertible.

8. $S = \begin{pmatrix} 105/110 & 0 \\ 0 & 68/75 \end{pmatrix} = \begin{pmatrix} 0.955 & 0 \\ 0 & 0.907 \end{pmatrix}$

9. $T = \begin{pmatrix} 1 & -0.3 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 0.7 & 0 \\ 0 & 0.8 \end{pmatrix} = \begin{pmatrix} 0.7 & -0.24 \\ 0 & 0.8 \end{pmatrix}$. $\det(T) = 0.56$. The team covers 56% of its original area — significantly compacted for the press.

10. Composition is $W_2 W_1$ (matrix multiplication), not $W_1 + W_2$ (addition). The student confused applying two functions in sequence ($f(g(x))$) with adding two functions ($f(x) + g(x)$). Two separate linear transformations compose via multiplication, not addition.

---

## Reflection Questions

1. Why can't translation (moving every point by a fixed offset) be represented as a matrix multiplication in standard coordinates?

2. If you compose a rotation and a scaling, does the order matter for the resulting shape? Does it matter for the resulting $\det$?

3. How is a neural network's sequence of layers analogous to the graphics pipeline ($M \cdot V \cdot P$)?

4. ⚽ A coach compresses the formation (det < 1) in the first half and expands it (det > 1) in the second. What is $\det$ of the overall two-half transformation? What does this mean tactically?

---

## Homework

Complete all practice problems (check your work against solutions).

**Coding lab:** Complete the Session 10 Jupyter notebook (provided separately).

**Watch:** "Essence of Linear Algebra — Chapter 3: Linear Transformations and Matrices" by 3Blue1Brown.

**Prepare for next session:** Determinants, Invertibility, Geometric Interpretation.
