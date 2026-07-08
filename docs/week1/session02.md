# Lecture 2 — Dot Product and Similarity

| 📅 Date | June 9, 2026 |
|---------|-------------|

## Lecture 2: Dot Product, Angles, Orthogonality, Projections, and Similarity

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 1

**Session:** 2 of 24

**Duration:** 90 Minutes

**Prerequisites:** Session 1 — Vectors and Geometry

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Compute the dot product of two vectors

✓ Find the angle between two vectors

✓ Determine whether two vectors are orthogonal

✓ Compute the projection of one vector onto another

✓ Calculate cosine similarity

✓ Explain how similarity measures power search engines, recommendation systems, and language models

---

## Why Are We Learning This?

In Session 1, we learned that data can be represented as vectors.

The next question is natural:

> **How do we compare two vectors?**

If a user searches "best Italian restaurants" and a webpage contains "top pasta places in Rome," how does a search engine know these are related?

The answer: it converts both into vectors and measures how similar they are.

The dot product is the mathematical operation that makes this possible.

---

## Connection to the Big Picture

| Concept | Where It Appears |
|---------|-----------------|
| Dot product | Neural network computations, every layer |
| Cosine similarity | Search engines, recommendation systems, RAG |
| Orthogonality | Independent features, PCA (Session 14) |
| Projections | Linear regression (Session 12), shadow/lighting in graphics |
| Angles between vectors | Measuring relationships in high-dimensional data |

---

## Part 1: The Dot Product

### Definition

Given two vectors of the same dimension:

$$\mathbf{u} = (u_1, u_2, \ldots, u_n)$$

$$\mathbf{v} = (v_1, v_2, \ldots, v_n)$$

The **dot product** (also called the **inner product** or **scalar product**) is:

$$\mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2 + \cdots + u_n v_n$$

Multiply corresponding components, then sum the results.

The result is a **scalar** (a single number), not a vector.

### Example 1: 2D Dot Product

$$\mathbf{u} = (3, 4)$$

$$\mathbf{v} = (2, 5)$$

$$\mathbf{u} \cdot \mathbf{v} = (3)(2) + (4)(5) = 6 + 20 = 26$$

### Example 2: 3D Dot Product

$$\mathbf{u} = (1, 2, 3)$$

$$\mathbf{v} = (4, -1, 2)$$

$$\mathbf{u} \cdot \mathbf{v} = (1)(4) + (2)(-1) + (3)(2) = 4 - 2 + 6 = 8$$

### Example 3: Dot Product Equals Zero

$$\mathbf{u} = (3, -4)$$

$$\mathbf{v} = (4, 3)$$

$$\mathbf{u} \cdot \mathbf{v} = (3)(4) + (-4)(3) = 12 - 12 = 0$$

When the dot product is zero, something special is happening. We will explore this in Part 3.

### Properties of the Dot Product

| Property | Statement |
|----------|-----------|
| Commutative | $\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$ |
| Distributive | $\mathbf{u} \cdot (\mathbf{v} + \mathbf{w}) = \mathbf{u} \cdot \mathbf{v} + \mathbf{u} \cdot \mathbf{w}$ |
| Scalar multiplication | $(c\mathbf{u}) \cdot \mathbf{v} = c(\mathbf{u} \cdot \mathbf{v})$ |
| Self dot product | $\mathbf{v} \cdot \mathbf{v} = \|\mathbf{v}\|^2$ |

The last property is powerful: the dot product of a vector with itself gives the **square of its magnitude**.

$$\mathbf{v} = (3, 4)$$

$$\mathbf{v} \cdot \mathbf{v} = 9 + 16 = 25 = \|\mathbf{v}\|^2$$

$$\|\mathbf{v}\| = \sqrt{25} = 5$$

This connects directly to what we learned in Session 1 about magnitude.

---

## Part 2: Angles Between Vectors

### The Geometric Formula

The dot product has a second, equivalent definition:

$$\mathbf{u} \cdot \mathbf{v} = \|\mathbf{u}\| \cdot \|\mathbf{v}\| \cdot \cos(\theta)$$

where $\theta$ is the **angle** between the two vectors.

### Solving for the Angle

Rearranging:

$$\cos(\theta) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \cdot \|\mathbf{v}\|}$$

$$\theta = \arccos\left(\frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \cdot \|\mathbf{v}\|}\right)$$

### Example 4: Finding the Angle

Find the angle between:

$$\mathbf{u} = (1, 0)$$

$$\mathbf{v} = (1, 1)$$

**Step 1:** Compute the dot product.

$$\mathbf{u} \cdot \mathbf{v} = (1)(1) + (0)(1) = 1$$

**Step 2:** Compute the magnitudes.

$$\|\mathbf{u}\| = \sqrt{1^2 + 0^2} = 1$$

$$\|\mathbf{v}\| = \sqrt{1^2 + 1^2} = \sqrt{2}$$

**Step 3:** Apply the formula.

$$\cos(\theta) = \frac{1}{1 \cdot \sqrt{2}} = \frac{1}{\sqrt{2}}$$

$$\theta = \arccos\left(\frac{1}{\sqrt{2}}\right) = 45°$$

### What the Sign of the Dot Product Tells Us

| Dot product | Angle | Geometric meaning |
|-------------|-------|-------------------|
| Positive | $0° < \theta < 90°$ | Vectors point in roughly the same direction |
| Zero | $\theta = 90°$ | Vectors are perpendicular (orthogonal) |
| Negative | $90° < \theta < 180°$ | Vectors point in roughly opposite directions |

**Intuition:** The dot product measures *how much two vectors agree in direction*.

---

## Part 3: Orthogonality

### Definition

Two vectors are **orthogonal** (perpendicular) if and only if:

$$\mathbf{u} \cdot \mathbf{v} = 0$$

### Example 5: Testing Orthogonality

Are these vectors orthogonal?

$$\mathbf{u} = (3, -4)$$

$$\mathbf{v} = (4, 3)$$

$$\mathbf{u} \cdot \mathbf{v} = (3)(4) + (-4)(3) = 12 - 12 = 0 \quad \checkmark$$

Yes, they are orthogonal.

### Example 6: Not Orthogonal

Are these vectors orthogonal?

$$\mathbf{u} = (1, 2)$$

$$\mathbf{v} = (3, 1)$$

$$\mathbf{u} \cdot \mathbf{v} = (1)(3) + (2)(1) = 3 + 2 = 5 \neq 0$$

No, they are not orthogonal.

### Why Orthogonality Matters

In data science and AI:

- **Orthogonal features** carry completely independent information (no redundancy).
- **PCA** (Session 14) finds orthogonal directions that capture the most variance in data.
- **Orthogonal matrices** preserve distances and angles — used in rotations and transformations (Session 10).

If you have a dataset with 100 features but many are correlated, orthogonality helps you find the true independent dimensions.

---

## Part 4: Vector Projections

### Motivation

Imagine you are walking northeast, but you want to know: how much of your movement is going east?

This is a **projection** — decomposing one vector along the direction of another.

### Scalar Projection

The **scalar projection** of $\mathbf{u}$ onto $\mathbf{v}$ tells you the length of the shadow $\mathbf{u}$ casts along $\mathbf{v}$:

$$\text{comp}_{\mathbf{v}} \mathbf{u} = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{v}\|}$$

### Vector Projection

The **vector projection** of $\mathbf{u}$ onto $\mathbf{v}$ gives the actual vector component:

$$\text{proj}_{\mathbf{v}} \mathbf{u} = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}} \cdot \mathbf{v} = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{v}\|^2} \cdot \mathbf{v}$$

### Example 7: Computing a Projection

Project $\mathbf{u} = (3, 4)$ onto $\mathbf{v} = (1, 0)$ (the x-axis).

**Step 1:** Dot product.

$$\mathbf{u} \cdot \mathbf{v} = (3)(1) + (4)(0) = 3$$

**Step 2:** Denominator.

$$\mathbf{v} \cdot \mathbf{v} = 1^2 + 0^2 = 1$$

**Step 3:** Projection.

$$\text{proj}_{\mathbf{v}} \mathbf{u} = \frac{3}{1} \cdot (1, 0) = (3, 0)$$

This makes geometric sense: the "east" component of $(3, 4)$ is $(3, 0)$.

### Example 8: General Projection

Project $\mathbf{u} = (2, 6)$ onto $\mathbf{v} = (3, 1)$.

**Step 1:** Dot product.

$$\mathbf{u} \cdot \mathbf{v} = (2)(3) + (6)(1) = 6 + 6 = 12$$

**Step 2:** Denominator.

$$\mathbf{v} \cdot \mathbf{v} = 9 + 1 = 10$$

**Step 3:** Projection.

$$\text{proj}_{\mathbf{v}} \mathbf{u} = \frac{12}{10} \cdot (3, 1) = 1.2 \cdot (3, 1) = (3.6, 1.2)$$

### Why Projections Matter

| Application | How projections are used |
|-------------|------------------------|
| Linear regression | The best-fit line is a projection of the data onto the model space |
| Computer graphics | Shadow casting, lighting calculations |
| Signal processing | Extracting frequency components from a signal |
| Dimensionality reduction | Projecting high-dimensional data onto principal components |

---

## Part 5: Cosine Similarity

### Definition

**Cosine similarity** measures the similarity between two vectors based on the angle between them, ignoring their magnitudes:

$$\text{cosine\_similarity}(\mathbf{u}, \mathbf{v}) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \cdot \|\mathbf{v}\|}$$

This is exactly $\cos(\theta)$ from Part 2.

### Key Insight

Cosine similarity separates **direction** from **magnitude**.

- Two documents about the same topic but of different lengths will have similar directions (high cosine similarity) even though their magnitudes differ.
- A short tweet and a long essay about machine learning can be recognized as related.

### Range of Values

| Value | Meaning |
|-------|---------|
| 1 | Vectors point in exactly the same direction (identical content) |
| 0 | Vectors are perpendicular (unrelated content) |
| −1 | Vectors point in exactly opposite directions |

### Example 9: Cosine Similarity

Compare:

$$\mathbf{u} = (1, 2, 3)$$

$$\mathbf{v} = (2, 4, 6)$$

**Step 1:** Dot product.

$$\mathbf{u} \cdot \mathbf{v} = 2 + 8 + 18 = 28$$

**Step 2:** Magnitudes.

$$\|\mathbf{u}\| = \sqrt{1 + 4 + 9} = \sqrt{14}$$

$$\|\mathbf{v}\| = \sqrt{4 + 16 + 36} = \sqrt{56} = 2\sqrt{14}$$

**Step 3:** Cosine similarity.

$$\frac{28}{\sqrt{14} \cdot 2\sqrt{14}} = \frac{28}{2 \cdot 14} = \frac{28}{28} = 1$$

Cosine similarity = 1. These vectors are **identical in direction** ($\mathbf{v}$ is just $\mathbf{u}$ scaled by 2).

### Example 10: Comparing Two Different Vectors

$$\mathbf{u} = (1, 0, 1)$$

$$\mathbf{v} = (0, 1, 0)$$

$$\mathbf{u} \cdot \mathbf{v} = 0 + 0 + 0 = 0$$

Cosine similarity = 0. These vectors are completely unrelated (orthogonal).

---

## Part 6: AI Applications

### Word Embeddings

Modern language models represent words as high-dimensional vectors (typically 100–1000+ dimensions).

The relationships between words are encoded in the geometry of these vectors.

**Classic example:**

$$\text{vector}(\text{King}) - \text{vector}(\text{Man}) + \text{vector}(\text{Woman}) \approx \text{vector}(\text{Queen})$$

This works because the dot product (and cosine similarity) captures semantic relationships.

### How Search Engines Work (Simplified)

1. Convert the search query into a vector.
2. Convert every document/webpage into a vector.
3. Compute cosine similarity between the query vector and each document vector.
4. Return documents ranked by similarity (highest first).

This is the core idea behind **TF-IDF** (Term Frequency–Inverse Document Frequency) and modern **embedding-based search**.

### Recommendation Systems

Netflix, Spotify, and Amazon all use vector similarity:

- Your preferences = a vector.
- Each movie/song/product = a vector.
- Recommendations = items whose vectors are most similar to yours.

### Neural Networks (Preview)

Every neuron in a neural network computes a dot product:

$$\text{output} = \sigma(\mathbf{w} \cdot \mathbf{x} + b)$$

where:
- $\mathbf{w}$ = weight vector (what the neuron has learned)
- $\mathbf{x}$ = input vector (the data)
- $b$ = bias (a scalar)
- $\sigma$ = activation function

The dot product $\mathbf{w} \cdot \mathbf{x}$ measures how well the input matches the pattern the neuron is looking for. This is why understanding the dot product is essential before studying neural networks in Session 23.

---

## Key Concepts Summary

| Concept | Formula | Result Type |
|---------|---------|-------------|
| Dot product | $\mathbf{u} \cdot \mathbf{v} = \sum u_i v_i$ | Scalar |
| Angle between vectors | $\theta = \arccos\left(\frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \|\mathbf{v}\|}\right)$ | Angle |
| Orthogonality test | $\mathbf{u} \cdot \mathbf{v} = 0$ | Boolean |
| Vector projection | $\text{proj}_{\mathbf{v}} \mathbf{u} = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{v}\|^2} \mathbf{v}$ | Vector |
| Cosine similarity | $\frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \|\mathbf{v}\|}$ | Scalar in [−1, 1] |

---

## Common Mistakes

**Mistake 1: Thinking the dot product returns a vector.**

The dot product always returns a scalar.

Incorrect: $(1,2) \cdot (3,4) = (3, 8)$ ✗

Correct: $(1)(3) + (2)(4) = 11$ ✓

**Mistake 2: Forgetting to normalize when computing cosine similarity.**

The cosine similarity requires dividing by both magnitudes. Skipping this gives you the dot product, not cosine similarity.

**Mistake 3: Mixing up the projection formula.**

The projection of $\mathbf{u}$ onto $\mathbf{v}$ divides by $\|\mathbf{v}\|^2$ (not $\|\mathbf{u}\|^2$). You project **onto** the vector in the denominator.

**Mistake 4: Confusing "similar" with "close."**

Cosine similarity measures direction (angle). Euclidean distance measures closeness (gap). Two vectors can be far apart (large distance) but very similar (small angle). The right choice depends on the application.

---

## Practice Problems

### Easy

1. Compute: $(1, 3) \cdot (2, 5)$

2. Compute: $(4, -1, 2) \cdot (3, 2, -1)$

3. Are $(1, 2)$ and $(-4, 2)$ orthogonal?

4. Compute $\|\mathbf{v}\|^2$ using the dot product: $\mathbf{v} = (5, 12)$

### Medium

5. Find the angle between $(1, 1)$ and $(1, 0)$. Express in degrees.

6. Compute the cosine similarity between $(3, 4)$ and $(4, 3)$.

7. Project $\mathbf{u} = (4, 2)$ onto $\mathbf{v} = (1, 1)$. What is the resulting vector?

8. Find the angle between $(1, 0, 0)$ and $(0, 1, 0)$.

### Challenge

9. A movie recommendation system represents users and movies as vectors. User A = $(5, 3, 1)$ and User B = $(1, 3, 5)$. Compute their cosine similarity. Interpret the result — are they similar users?

10. In a search engine, Query = $(1, 0, 1, 0)$ and Document 1 = $(1, 1, 1, 0)$, Document 2 = $(0, 0, 1, 1)$. Which document is more relevant? Use cosine similarity to decide.

---

## Solutions to Practice Problems

### Easy

1. $(1)(2) + (3)(5) = 2 + 15 = 17$

2. $(4)(3) + (-1)(2) + (2)(-1) = 12 - 2 - 2 = 8$

3. $(1)(-4) + (2)(2) = -4 + 4 = 0$ → Yes, orthogonal ✓

4. $\mathbf{v} \cdot \mathbf{v} = 25 + 144 = 169$, so $\|\mathbf{v}\| = 13$

### Medium

5. $\cos\theta = \frac{(1)(1)+(1)(0)}{\sqrt{2} \cdot 1} = \frac{1}{\sqrt{2}}$, so $\theta = 45°$

6. Dot product: $12 + 12 = 24$. Magnitudes: $\sqrt{25} = 5$ and $\sqrt{25} = 5$. Cosine sim $= 24/25 = 0.96$

7. $\frac{(4)(1)+(2)(1)}{1+1} \cdot (1,1) = \frac{6}{2} \cdot (1,1) = (3, 3)$

8. $\cos\theta = \frac{0}{1 \cdot 1} = 0$, so $\theta = 90°$

### Challenge

9. Dot product: $5 + 9 + 5 = 19$. $\|A\| = \sqrt{35}$, $\|B\| = \sqrt{35}$. Cosine sim $= 19/35 \approx 0.543$. Moderate similarity — these users have some overlap but different preferences (A prefers the first category, B prefers the third).

10. Query · Doc1 $= 1+0+1+0 = 2$, $\|Q\| = \sqrt{2}$, $\|D1\| = \sqrt{3}$, sim $= 2/\sqrt{6} \approx 0.816$. Query · Doc2 $= 0+0+1+0 = 1$, $\|D2\| = \sqrt{2}$, sim $= 1/2 = 0.5$. Document 1 is more relevant.

---

## Reflection Questions

1. Why does cosine similarity ignore magnitude? When is that an advantage, and when could it be a problem?

2. A neuron in a neural network computes $\mathbf{w} \cdot \mathbf{x}$. What is the neuron really doing geometrically?

3. If two word vectors have a cosine similarity of 0.95, what does that tell you about the words?

4. How does the projection formula relate to the idea of "casting a shadow"?

---

## Homework

Complete all practice problems (check your work against the solutions).

**Coding lab:** Complete the Python lab for Session 2 (provided separately). Run each cell and study the visualizations.

**Watch:** "Essence of Linear Algebra — Chapter 9: Dot Products" by 3Blue1Brown.

**Prepare for next session:** Cross Product, Lines and Planes in Space.
