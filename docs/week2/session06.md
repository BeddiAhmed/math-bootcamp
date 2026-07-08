# Lecture 6 — Basis, Dimension, and Change of Basis

| 📅 Date | June 16, 2026 |
|---------|--------------|

## Lecture 6: Basis, Dimension, Coordinate Systems, and Change of Basis

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 2

**Session:** 6 of 24

**Duration:** 90 Minutes

**Prerequisites:** Session 5 — Linear Combinations, Span, Linear Independence

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Define what a basis is and verify that a set of vectors forms one

✓ Find the coordinates of a vector relative to a given basis

✓ Compute the dimension of a vector space or subspace

✓ Construct and apply a change-of-basis matrix

✓ Explain why choosing the right basis matters for PCA, graphics, and data representation

---

## Why Are We Learning This?

Session 5 taught us two independent ideas: **span** (what vectors can reach) and **independence** (which vectors are non-redundant). A **basis** is where these ideas meet — a set of vectors that is simultaneously independent and spans the entire space. It is the minimal, complete toolkit for describing a space.

The deeper insight is that **the same data looks different depending on your basis**, and choosing the right one can transform a hard problem into a trivial one.

> **PCA is a change of basis.** You rotate from the original feature axes to new axes that align with the directions of maximum variance in the data. In the new basis, the first few coordinates capture most of the information, and the rest can be discarded.

> **Every 3D game performs dozens of change-of-basis operations per frame** — converting between world coordinates, camera coordinates, and screen coordinates.

> **Fourier transforms are a change of basis** — from the time domain to the frequency domain.

This session gives you the language and mechanics to understand all of these.

---

## Connection to the Big Picture

| Concept | Where It Appears |
|---------|-----------------|
| Basis | Coordinate systems, every representation of data |
| Dimension | Intrinsic complexity of data, rank of matrices (Session 9) |
| Coordinates | How we numerically represent vectors in a computer |
| Change of basis | PCA (Session 14), graphics transforms (Session 10), Fourier analysis |
| Standard basis | Default coordinates, the identity matrix (Session 7) |

---

## Part 1: What Is a Basis?

### Definition

A **basis** for a vector space $V$ is a set of vectors $\{\mathbf{b}_1, \mathbf{b}_2, \ldots, \mathbf{b}_n\}$ that satisfies two conditions:

1. **Linearly independent** — no vector in the set is redundant.
2. **Spans $V$** — every vector in $V$ can be written as a linear combination of the basis vectors.

A basis is the **minimum spanning set** and the **maximum independent set** simultaneously.

### Example 1: The Standard Basis in $\mathbb{R}^2$

$$\mathbf{e}_1 = (1, 0), \quad \mathbf{e}_2 = (0, 1)$$

**Independent?** $c_1(1,0) + c_2(0,1) = (0,0) \implies c_1 = c_2 = 0$. ✓

**Spans $\mathbb{R}^2$?** Any $(x, y) = x(1,0) + y(0,1)$. ✓

This is called the **standard basis** or **canonical basis**.

### Example 2: A Non-Standard Basis in $\mathbb{R}^2$

$$\mathbf{b}_1 = (1, 1), \quad \mathbf{b}_2 = (1, -1)$$

**Independent?** $c_1(1,1) + c_2(1,-1) = (0,0) \implies c_1 + c_2 = 0$ and $c_1 - c_2 = 0$. The only solution is $c_1 = c_2 = 0$. ✓

**Spans $\mathbb{R}^2$?** Given any $(x, y)$, can we find $c_1, c_2$?

$$c_1 + c_2 = x, \quad c_1 - c_2 = y$$

$$c_1 = \frac{x + y}{2}, \quad c_2 = \frac{x - y}{2}$$

This always has a solution. ✓

So $\{(1, 1), (1, -1)\}$ is a valid basis for $\mathbb{R}^2$ — just not the standard one.

### Example 3: Not a Basis

$$\{(1, 2), (2, 4)\}$$

These are dependent (one is a scalar multiple of the other). They fail condition 1 and only span a line, not all of $\mathbb{R}^2$. ✗ Not a basis.

$$\{(1, 0), (0, 1), (1, 1)\}$$

These span $\mathbb{R}^2$ but are not independent (three vectors in $\mathbb{R}^2$). Fail condition 1. ✗ Not a basis (it's a spanning set, but not minimal).

---

## Part 2: The Standard Basis

### In $\mathbb{R}^n$

The standard basis consists of $n$ vectors, each with a 1 in one position and 0s everywhere else:

$$\mathbf{e}_1 = (1, 0, 0, \ldots, 0)$$
$$\mathbf{e}_2 = (0, 1, 0, \ldots, 0)$$
$$\vdots$$
$$\mathbf{e}_n = (0, 0, 0, \ldots, 1)$$

### Why It's Special

In the standard basis, the coordinates of a vector are just its components:

$$\mathbf{v} = (3, 5, -2) = 3\mathbf{e}_1 + 5\mathbf{e}_2 + (-2)\mathbf{e}_3$$

The coordinates are $(3, 5, -2)$ — they match the vector itself. This is why we usually don't even think about the basis.

But in a different basis, the same vector would have different coordinates.

---

## Part 3: Coordinates Relative to a Basis

### The Key Idea

Given a basis $B = \{\mathbf{b}_1, \mathbf{b}_2, \ldots, \mathbf{b}_n\}$ and a vector $\mathbf{v}$, the **coordinates of $\mathbf{v}$ in basis $B$** are the unique scalars $c_1, c_2, \ldots, c_n$ such that:

$$\mathbf{v} = c_1\mathbf{b}_1 + c_2\mathbf{b}_2 + \cdots + c_n\mathbf{b}_n$$

We write:

$$[\mathbf{v}]_B = (c_1, c_2, \ldots, c_n)$$

The vector $\mathbf{v}$ hasn't changed — only its **description** (coordinates) has changed.

### Example 4: Finding Coordinates

Basis $B = \{(1, 1), (1, -1)\}$. Find the coordinates of $\mathbf{v} = (3, 1)$ in basis $B$.

Solve: $c_1(1, 1) + c_2(1, -1) = (3, 1)$

$$c_1 + c_2 = 3$$
$$c_1 - c_2 = 1$$

Adding: $2c_1 = 4 \implies c_1 = 2$. Subtracting: $2c_2 = 2 \implies c_2 = 1$.

$$[\mathbf{v}]_B = (2, 1)$$

**Verify:** $2(1,1) + 1(1,-1) = (2,2) + (1,-1) = (3,1)$ ✓

### Example 5: Same Vector, Different Coordinates

The vector $\mathbf{v} = (3, 1)$ has:

| Basis | Coordinates | Meaning |
|-------|------------|---------|
| Standard $\{(1,0), (0,1)\}$ | $(3, 1)$ | 3 right, 1 up |
| $B = \{(1,1), (1,-1)\}$ | $(2, 1)$ | 2 along "northeast" + 1 along "southeast" |

Same vector, different numbers. Like describing the same location with different map projections.

### Example 6: Coordinates in $\mathbb{R}^3$

Basis $B = \{(1, 0, 1), (0, 1, 1), (1, 1, 0)\}$. Find $[\mathbf{v}]_B$ for $\mathbf{v} = (2, 3, 3)$.

Solve:

$$c_1(1,0,1) + c_2(0,1,1) + c_3(1,1,0) = (2, 3, 3)$$

$$c_1 + c_3 = 2$$
$$c_2 + c_3 = 3$$
$$c_1 + c_2 = 3$$

From equations 1 and 3: $c_2 - c_3 = 1$. Combined with equation 2: $2c_2 = 4 \implies c_2 = 2$, $c_3 = 1$, $c_1 = 1$.

$$[\mathbf{v}]_B = (1, 2, 1)$$

**Verify:** $1(1,0,1) + 2(0,1,1) + 1(1,1,0) = (1,0,1) + (0,2,2) + (1,1,0) = (2, 3, 3)$ ✓

---

## Part 4: Dimension

### Definition

The **dimension** of a vector space is the number of vectors in any basis.

This is well-defined because **all bases for a given space have the same number of vectors**.

| Space | Dimension | Basis example |
|-------|-----------|--------------|
| $\mathbb{R}^2$ | 2 | $\{(1,0), (0,1)\}$ |
| $\mathbb{R}^3$ | 3 | $\{(1,0,0), (0,1,0), (0,0,1)\}$ |
| $\mathbb{R}^n$ | $n$ | Standard basis with $n$ vectors |
| Line through origin in $\mathbb{R}^3$ | 1 | $\{(1,2,3)\}$ (any direction vector) |
| Plane through origin in $\mathbb{R}^3$ | 2 | Any two independent vectors in the plane |
| The zero space $\{\mathbf{0}\}$ | 0 | Empty set (no basis vectors needed) |

### Subspace Dimension

A **subspace** is a smaller vector space living inside a larger one. Its dimension tells you its intrinsic complexity.

**Example:** The span of $\{(1, 0, 0), (0, 1, 0)\}$ in $\mathbb{R}^3$ is the xy-plane. It is a 2-dimensional subspace of 3-dimensional space.

### Connection to Data

If your data matrix has rank $r$ (out of $n$ features), the data lives in an $r$-dimensional subspace of $\mathbb{R}^n$.

- Rank $r = n$: data uses all available dimensions (full rank).
- Rank $r < n$: data has redundancy. You can represent it with $r$ features instead of $n$.

---

## Part 5: Change of Basis

### The Problem

You have a vector described in one basis (say, the standard basis) and you want its coordinates in another basis $B$.

### The Change-of-Basis Matrix

Let $B = \{\mathbf{b}_1, \mathbf{b}_2, \ldots, \mathbf{b}_n\}$ be a new basis. Form the matrix $P$ whose columns are the basis vectors:

$$P = [\mathbf{b}_1 \mid \mathbf{b}_2 \mid \cdots \mid \mathbf{b}_n]$$

**Standard → B coordinates:**

$$[\mathbf{v}]_B = P^{-1}\mathbf{v}$$

**B → Standard coordinates:**

$$\mathbf{v} = P[\mathbf{v}]_B$$

The matrix $P$ converts from $B$-coordinates to standard coordinates. Its inverse $P^{-1}$ converts the other way.

### Example 7: Change of Basis with a Matrix

Basis $B = \{(1, 1), (1, -1)\}$. Find the coordinates of $\mathbf{v} = (3, 1)$ in basis $B$.

$$P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

$$P^{-1} = \frac{1}{-2}\begin{pmatrix} -1 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 1/2 & 1/2 \\ 1/2 & -1/2 \end{pmatrix}$$

$$[\mathbf{v}]_B = P^{-1}\mathbf{v} = \begin{pmatrix} 1/2 & 1/2 \\ 1/2 & -1/2 \end{pmatrix}\begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$$

This matches our answer from Example 4.

### Between Two Non-Standard Bases

To go from basis $A$ to basis $B$ (neither standard):

$$[\mathbf{v}]_B = P_B^{-1} P_A [\mathbf{v}]_A$$

The matrix $P_B^{-1}P_A$ is the **transition matrix** from $A$ to $B$.

---

## Part 6: Orthonormal Bases

### Definition

A basis is **orthonormal** if all basis vectors:

1. Are **orthogonal** to each other (pairwise dot product = 0).
2. Have **unit length** (norm = 1).

### Why Orthonormal Bases Are Special

With an orthonormal basis $\{\mathbf{q}_1, \mathbf{q}_2, \ldots, \mathbf{q}_n\}$, finding coordinates becomes trivially easy:

$$c_i = \mathbf{v} \cdot \mathbf{q}_i$$

No system of equations to solve — just compute dot products.

**Proof:** Since $\mathbf{v} = c_1\mathbf{q}_1 + c_2\mathbf{q}_2 + \cdots$, taking the dot product with $\mathbf{q}_i$:

$$\mathbf{v} \cdot \mathbf{q}_i = c_i(\mathbf{q}_i \cdot \mathbf{q}_i) + \sum_{j \neq i} c_j (\mathbf{q}_j \cdot \mathbf{q}_i)$$

All cross terms vanish (orthogonality) and $\mathbf{q}_i \cdot \mathbf{q}_i = 1$ (unit length), so $\mathbf{v} \cdot \mathbf{q}_i = c_i$.

### Example 8: Orthonormal Basis

$$\mathbf{q}_1 = \left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right), \quad \mathbf{q}_2 = \left(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)$$

**Verify orthonormality:**
- $\mathbf{q}_1 \cdot \mathbf{q}_2 = \frac{1}{2} - \frac{1}{2} = 0$ ✓ (orthogonal)
- $\|\mathbf{q}_1\| = \sqrt{1/2 + 1/2} = 1$ ✓ (unit length)

**Coordinates of $\mathbf{v} = (3, 1)$:**

$$c_1 = \mathbf{v} \cdot \mathbf{q}_1 = \frac{3}{\sqrt{2}} + \frac{1}{\sqrt{2}} = \frac{4}{\sqrt{2}} = 2\sqrt{2} \approx 2.83$$

$$c_2 = \mathbf{v} \cdot \mathbf{q}_2 = \frac{3}{\sqrt{2}} - \frac{1}{\sqrt{2}} = \frac{2}{\sqrt{2}} = \sqrt{2} \approx 1.41$$

For orthonormal bases, the change-of-basis matrix $P$ satisfies $P^{-1} = P^T$ (transpose equals inverse). This makes computation much faster and is why PCA specifically seeks orthonormal principal components.

---

## Part 7: Applications

### PCA as a Change of Basis

Principal Component Analysis (Session 14) works exactly like this:

1. Start with data in the standard basis (original features).
2. Find orthonormal directions of maximum variance (principal components).
3. Change basis to these new directions.
4. In the new basis, the first few coordinates capture most of the information.
5. Discard the rest → dimensionality reduction.

The principal components form an orthonormal basis. PCA is literally change of basis + truncation.

### Computer Graphics: Coordinate Transforms

A 3D game engine maintains multiple coordinate systems:

| Coordinate system | Basis | Purpose |
|-------------------|-------|---------|
| **World** | Standard | Absolute positions of objects |
| **Camera** | Camera's right, up, forward | What the player sees |
| **Screen** | Pixel (x, y) | What gets drawn on the display |

Converting between these is a change of basis at every frame, for every vertex.

### Machine Learning: Feature Engineering

Choosing features is choosing a basis. Raw pixels vs. edge detectors vs. frequency components — these are all different bases for representing images.

The learned representations inside a neural network can be thought of as a data-driven change of basis: the network learns the basis in which the classification problem becomes linearly separable.

---

## Key Concepts Summary

| Concept | Definition | Key Property |
|---------|-----------|-------------|
| Basis | Independent + spans the space | Minimal complete set |
| Dimension | Number of vectors in any basis | Same for all bases of a space |
| Coordinates $[\mathbf{v}]_B$ | Coefficients in basis $B$ | Unique for each vector |
| Change-of-basis matrix $P$ | Columns = new basis vectors | $[\mathbf{v}]_B = P^{-1}\mathbf{v}$ |
| Orthonormal basis | Orthogonal + unit length | $c_i = \mathbf{v} \cdot \mathbf{q}_i$, $P^{-1} = P^T$ |

---

## Common Mistakes

**Mistake 1: Confusing "coordinates" with "the vector itself."**

The vector $\mathbf{v}$ is a geometric object (an arrow in space). Its coordinates are just numbers that describe it relative to a chosen basis. Change the basis, change the numbers — same arrow.

**Mistake 2: Applying $P$ when you should apply $P^{-1}$.**

$P$ takes B-coordinates to standard. $P^{-1}$ takes standard to B-coordinates. Think: "$P$ **produces** standard coordinates from B."

**Mistake 3: Assuming every set of $n$ vectors in $\mathbb{R}^n$ is a basis.**

Only if they're independent. $\{(1,0), (2,0)\}$ has 2 vectors in $\mathbb{R}^2$ but is not a basis (they're parallel).

**Mistake 4: Thinking dimension depends on the number of vectors you happen to be looking at.**

Dimension is a property of the space, not of a particular set of vectors. $\mathbb{R}^3$ is always 3-dimensional whether you're looking at 2 vectors or 200.

---

## Practice Problems

### Easy

1. Verify that $\{(1, 0), (0, 1)\}$ is a basis for $\mathbb{R}^2$.

2. What is the dimension of the span of $\{(1, 2, 3), (2, 4, 6)\}$?

3. Find the coordinates of $\mathbf{v} = (5, 3)$ in the standard basis.

4. Are $\{(1, 0, 0), (0, 1, 0), (0, 0, 1)\}$ orthonormal?

### Medium

5. Basis $B = \{(2, 1), (1, 3)\}$. Find $[\mathbf{v}]_B$ for $\mathbf{v} = (7, 8)$.

6. Construct the change-of-basis matrix $P$ for $B = \{(1, 1), (1, -1)\}$. Compute $P^{-1}$. Use it to find $[(4, 2)]_B$.

7. Verify that $\mathbf{q}_1 = (3/5, 4/5)$ and $\mathbf{q}_2 = (-4/5, 3/5)$ form an orthonormal basis. Find the coordinates of $(7, 1)$ using dot products.

8. A subspace of $\mathbb{R}^4$ is spanned by $\{(1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 1, 1)\}$. What is its dimension?

### Challenge

9. You have data in basis $A = \{(1, 1), (0, 1)\}$ with coordinates $[\mathbf{v}]_A = (3, 2)$. Convert to standard coordinates, then to basis $B = \{(1, 0), (1, 1)\}$.

10. Explain in your own words why PCA is a change of basis. What makes the PCA basis "better" than the original feature axes for dimensionality reduction?

---

## Solutions

### Easy

1. Independent: $(c_1, c_2) = (0,0)$ only. Span: $(x,y) = x(1,0) + y(0,1)$. ✓ Basis.

2. $(2,4,6) = 2(1,2,3)$, so rank = 1. Dimension = 1 (a line).

3. $(5, 3)$ in standard basis = $(5, 3)$. The coordinates equal the components.

4. Orthogonal: $\mathbf{e}_i \cdot \mathbf{e}_j = 0$ for $i \neq j$ ✓. Unit length: $\|\mathbf{e}_i\| = 1$ ✓. Yes, orthonormal.

### Medium

5. Solve $c_1(2,1) + c_2(1,3) = (7,8)$: $2c_1 + c_2 = 7$, $c_1 + 3c_2 = 8$. From eq. 1: $c_2 = 7 - 2c_1$. Into eq. 2: $c_1 + 21 - 6c_1 = 8 \implies c_1 = 13/5 = 2.6$, $c_2 = 7 - 5.2 = 1.8$. $[\mathbf{v}]_B = (2.6, 1.8)$.

6. $P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, $\det(P) = -2$. $P^{-1} = \begin{pmatrix} 1/2 & 1/2 \\ 1/2 & -1/2 \end{pmatrix}$. $[(4,2)]_B = P^{-1}(4,2)^T = (3, 1)$. Verify: $3(1,1) + 1(1,-1) = (4,2)$ ✓.

7. $\mathbf{q}_1 \cdot \mathbf{q}_2 = -12/25 + 12/25 = 0$ ✓. $\|\mathbf{q}_1\| = \sqrt{9/25 + 16/25} = 1$ ✓. Coordinates: $c_1 = (7)(3/5) + (1)(4/5) = 25/5 = 5$. $c_2 = (7)(-4/5) + (1)(3/5) = -25/5 = -5$. Verify: $5(3/5, 4/5) + (-5)(-4/5, 3/5) = (3,4) + (4,-3) = (7, 1)$ ✓.

8. Check: $(1,1,1,1) = (1,0,1,0) + (0,1,0,1)$. So the third vector is dependent. Rank = 2. Dimension = 2.

### Challenge

9. Standard coords: $\mathbf{v} = 3(1,1) + 2(0,1) = (3, 5)$. Now find $[(3,5)]_B$ where $B = \{(1,0), (1,1)\}$: $c_1(1,0) + c_2(1,1) = (3,5) \implies c_1 + c_2 = 3, c_2 = 5 \implies c_1 = -2$. $[\mathbf{v}]_B = (-2, 5)$.

10. PCA finds orthonormal directions (principal components) where the data varies the most. Changing basis to these directions means each new coordinate captures maximum remaining variance. The first coordinate gets the most variance, the second gets the next most, etc. Because variance decays, the last coordinates carry very little information and can be dropped with minimal loss. The PCA basis is "better" because it concentrates information into fewer coordinates.

---

## Reflection Questions

1. If you have a 1000-dimensional dataset but only need 10 principal components, what does that say about the dimension of the subspace your data lives in?

2. In a video game, why would the game engine need multiple coordinate systems instead of just using world coordinates for everything?

3. Why is it useful that orthonormal bases let you find coordinates with just dot products instead of solving a system?

4. If two people describe the same city using different map projections, how is that analogous to using different bases?

---

## Homework

Complete all practice problems (check your work against the solutions).

**Coding lab:** Complete the Session 6 Python lab (provided separately).

**Watch:** "Essence of Linear Algebra — Chapter 13: Change of Basis" by 3Blue1Brown.

**Prepare for next session:** Matrix Fundamentals, Matrix Arithmetic, Matrix Multiplication.
