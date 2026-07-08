# Lecture 7 — Matrix Fundamentals and Multiplication

| 📅 Date | June 17, 2026 |
|---------|--------------|

## Lecture 7: Matrix Fundamentals, Matrix Arithmetic, and Matrix Multiplication

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 2

**Session:** 7 of 24

**Duration:** 90 Minutes

**Prerequisites:** Sessions 5–6 (Linear Combinations, Basis, Change of Basis)

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Read, create, and index matrices using proper notation

✓ Perform matrix addition, scalar multiplication, and transposition

✓ Multiply a matrix by a vector and interpret the result geometrically

✓ Multiply two matrices together and understand when multiplication is defined

✓ Identify special matrices (identity, zero, diagonal, symmetric)

✓ Explain why matrix multiplication is the central operation in neural networks

---

## Why Are We Learning This?

A matrix is a rectangular grid of numbers — and it is arguably the most important data structure in all of scientific computing and AI.

| What you're doing | What's actually happening |
|-------------------|--------------------------|
| Running a neural network forward pass | Matrix multiplications |
| Displaying a 3D scene | Matrix multiplications |
| Training a model with gradient descent | Matrix operations |
| Storing a grayscale image | The image is a matrix |
| Solving a system of equations | Matrix operations |
| Computing PCA | Matrix decomposition |

NumPy, PyTorch, TensorFlow, and every GPU on Earth are optimized for one thing above all: **fast matrix multiplication**. Understanding this operation deeply is non-negotiable for anyone in CS or AI.

---

## Part 1: What Is a Matrix?

### Definition

A **matrix** is a rectangular array of numbers arranged in rows and columns.

An $m \times n$ matrix has $m$ rows and $n$ columns:

$$A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{pmatrix}$$

The entry in row $i$, column $j$ is written $a_{ij}$ (or $A_{ij}$).

### Size Convention

Always state rows first: a $3 \times 2$ matrix has **3 rows** and **2 columns**.

$$A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{pmatrix} \quad \text{(3×2)}$$

### Example 1: Matrices Everywhere

**A grayscale image** (28×28 pixels, like MNIST digits):

$$\text{Image} = \begin{pmatrix} 0 & 0 & 128 & \cdots \\ 0 & 200 & 255 & \cdots \\ \vdots & & & \ddots \end{pmatrix}_{28 \times 28}$$

Each entry is a pixel intensity (0 = black, 255 = white).

**A dataset** (rows = samples, columns = features):

$$X = \begin{pmatrix} 170 & 65 & 25 \\ 180 & 80 & 30 \\ 155 & 50 & 22 \end{pmatrix}$$

Row 1 = Person 1 (height 170cm, weight 65kg, age 25). Columns = features.

**A neural network weight matrix** connecting 3 inputs to 2 outputs:

$$W = \begin{pmatrix} 0.5 & -0.3 & 0.8 \\ 0.1 & 0.7 & -0.2 \end{pmatrix}_{2 \times 3}$$

### Rows and Columns as Vectors

Every matrix can be viewed as a collection of vectors:

**Row vectors:** Each row is a vector.

$$A = \begin{pmatrix} — \mathbf{r}_1 — \\ — \mathbf{r}_2 — \\ — \mathbf{r}_3 — \end{pmatrix}$$

**Column vectors:** Each column is a vector.

$$A = \begin{pmatrix} | & | & | \\ \mathbf{c}_1 & \mathbf{c}_2 & \mathbf{c}_3 \\ | & | & | \end{pmatrix}$$

This dual view is extremely important. We will use both perspectives throughout the course.

---

## Part 2: Matrix Arithmetic

### Addition

Add corresponding entries. Both matrices must have the **same size**.

$$\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} + \begin{pmatrix} 5 & 6 \\ 7 & 8 \end{pmatrix} = \begin{pmatrix} 6 & 8 \\ 10 & 12 \end{pmatrix}$$

### Scalar Multiplication

Multiply every entry by the scalar.

$$3 \cdot \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} = \begin{pmatrix} 3 & 6 \\ 9 & 12 \end{pmatrix}$$

### Transpose

The **transpose** $A^T$ flips rows and columns: row $i$ becomes column $i$.

$$A = \begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{pmatrix}_{2 \times 3} \quad \implies \quad A^T = \begin{pmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{pmatrix}_{3 \times 2}$$

**Rule:** $(A^T)_{ij} = A_{ji}$

**Properties:**

| Property | Statement |
|----------|-----------|
| Double transpose | $(A^T)^T = A$ |
| Sum | $(A + B)^T = A^T + B^T$ |
| Scalar | $(cA)^T = cA^T$ |
| Product | $(AB)^T = B^T A^T$ (order reverses!) |

The last property — the transpose of a product reverses the order — will matter for backpropagation in Session 23.

---

## Part 3: Matrix–Vector Multiplication

### Definition

Multiplying an $m \times n$ matrix by an $n \times 1$ vector produces an $m \times 1$ vector:

$$A\mathbf{x} = \begin{pmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \\ a_{31} & a_{32} \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} a_{11}x_1 + a_{12}x_2 \\ a_{21}x_1 + a_{22}x_2 \\ a_{31}x_1 + a_{32}x_2 \end{pmatrix}$$

Each output entry is the **dot product** of a row of $A$ with the vector $\mathbf{x}$.

### Two Equivalent Interpretations

**Row interpretation:** Each output is a dot product of a row with $\mathbf{x}$.

$$\text{output}_i = \text{row}_i \cdot \mathbf{x}$$

**Column interpretation:** The output is a linear combination of columns of $A$, weighted by $\mathbf{x}$.

$$A\mathbf{x} = x_1 \cdot \mathbf{col}_1 + x_2 \cdot \mathbf{col}_2 + \cdots$$

The column interpretation connects directly to Session 5 (linear combinations) and Session 6 (change of basis: $\mathbf{v} = P[\mathbf{v}]_B$).

### Example 2: Matrix–Vector Product

$$\begin{pmatrix} 2 & 1 \\ 0 & 3 \\ -1 & 2 \end{pmatrix} \begin{pmatrix} 4 \\ 1 \end{pmatrix}$$

**Row-by-row:**

$$= \begin{pmatrix} 2(4) + 1(1) \\ 0(4) + 3(1) \\ -1(4) + 2(1) \end{pmatrix} = \begin{pmatrix} 9 \\ 3 \\ -2 \end{pmatrix}$$

**Column view:**

$$= 4 \begin{pmatrix} 2 \\ 0 \\ -1 \end{pmatrix} + 1 \begin{pmatrix} 1 \\ 3 \\ 2 \end{pmatrix} = \begin{pmatrix} 8 \\ 0 \\ -4 \end{pmatrix} + \begin{pmatrix} 1 \\ 3 \\ 2 \end{pmatrix} = \begin{pmatrix} 9 \\ 3 \\ -2 \end{pmatrix}$$

Same answer, two ways to think about it.

### Neural Network Connection

A single layer (without activation) computes:

$$\mathbf{y} = W\mathbf{x} + \mathbf{b}$$

This is a matrix–vector multiplication plus a bias. With $n$ inputs and $m$ neurons:

- $W$ is $m \times n$ (weight matrix)
- $\mathbf{x}$ is $n \times 1$ (input)
- $\mathbf{b}$ is $m \times 1$ (bias)
- $\mathbf{y}$ is $m \times 1$ (output)

Each row of $W$ is one neuron's weight vector. The dot product of that row with the input is the neuron's pre-activation output.

---

## Part 4: Matrix–Matrix Multiplication

### Definition

To multiply $A$ ($m \times n$) by $B$ ($n \times p$), the number of columns of $A$ must equal the number of rows of $B$. The result $C = AB$ is $m \times p$.

$$C_{ij} = \sum_{k=1}^{n} A_{ik} B_{kj} = \text{row } i \text{ of } A \cdot \text{column } j \text{ of } B$$

### The Size Rule

$$(m \times \fbox{n}) \cdot (\fbox{n} \times p) = (m \times p)$$

The inner dimensions must match. The outer dimensions give the result size.

### Example 3: 2×2 Times 2×2

$$\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} \begin{pmatrix} 5 & 6 \\ 7 & 8 \end{pmatrix}$$

$$C_{11} = 1(5) + 2(7) = 19$$
$$C_{12} = 1(6) + 2(8) = 22$$
$$C_{21} = 3(5) + 4(7) = 43$$
$$C_{22} = 3(6) + 4(8) = 50$$

$$= \begin{pmatrix} 19 & 22 \\ 43 & 50 \end{pmatrix}$$

### Example 4: Non-Square Matrices

$$\begin{pmatrix} 1 & 0 & 2 \\ 3 & 1 & -1 \end{pmatrix}_{2 \times 3} \begin{pmatrix} 4 \\ 1 \\ 2 \end{pmatrix}_{3 \times 1} = \begin{pmatrix} 1(4)+0(1)+2(2) \\ 3(4)+1(1)+(-1)(2) \end{pmatrix} = \begin{pmatrix} 8 \\ 11 \end{pmatrix}_{2 \times 1}$$

$(2 \times 3)(3 \times 1) = (2 \times 1)$ ✓

### Critical Property: Non-Commutativity

$$AB \neq BA \text{ in general}$$

Even when both products are defined, the results are usually different.

$$A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}, \quad B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

$$AB = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}, \quad BA = \begin{pmatrix} 0 & 1 \\ 1 & 2 \end{pmatrix}$$

$AB \neq BA$. This is fundamentally different from scalar multiplication, and it matters: in a neural network, the order of layers matters.

### Matrix Multiplication as Composition

If $A$ represents one transformation and $B$ represents another, then $AB$ represents applying $B$ first, then $A$.

$$AB\mathbf{x} = A(B\mathbf{x})$$

"Apply $B$ to $\mathbf{x}$, then apply $A$ to the result."

This is why order matters: rotating then scaling is different from scaling then rotating.

---

## Part 5: Special Matrices

### Identity Matrix $I$

The identity matrix has 1s on the diagonal and 0s everywhere else:

$$I_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

**Property:** $AI = IA = A$ for any compatible matrix $A$.

The identity matrix is the matrix equivalent of the number 1. Its columns are the standard basis vectors.

### Zero Matrix

All entries are 0. Acts like the number 0: $A + 0 = A$, $A \cdot 0 = 0$.

### Diagonal Matrix

Nonzero entries only on the diagonal:

$$D = \begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix}$$

Diagonal matrices scale each axis independently. $D\mathbf{x}$ stretches the $x$-component by 3 and the $y$-component by 5.

### Symmetric Matrix

$A$ is symmetric if $A = A^T$ (the matrix equals its transpose):

$$S = \begin{pmatrix} 2 & 3 \\ 3 & 5 \end{pmatrix}$$

$S_{12} = S_{21} = 3$ ✓

Covariance matrices (used in PCA) are always symmetric. Symmetric matrices have especially nice properties: real eigenvalues and orthogonal eigenvectors (Session 13).

---

## Part 6: Matrix Multiplication in Practice

### Batch Processing in Neural Networks

In practice, neural networks don't process one input at a time. They process a **batch** of inputs simultaneously using matrix multiplication.

If $X$ is a $\text{batch\_size} \times n$ matrix (each row is one input), and $W$ is $n \times m$ (weight matrix), then:

$$Y = XW$$

produces a $\text{batch\_size} \times m$ output matrix where each row is one output.

A batch of 64 inputs with 784 features (MNIST images), processed by a layer with 128 neurons:

$$(64 \times 784) \cdot (784 \times 128) = (64 \times 128)$$

All 64 images processed in one matrix multiplication. This is why GPUs — which are designed for parallel matrix math — are essential for deep learning.

### Computational Complexity

Multiplying an $(m \times n)$ matrix by an $(n \times p)$ matrix requires $m \cdot n \cdot p$ multiplications.

For large neural networks, this can be billions of operations per forward pass. Optimizing matrix multiplication is one of the most important problems in computer science.

---

## Key Concepts Summary

| Concept | Rule | NumPy |
|---------|------|-------|
| Matrix size | $m$ rows × $n$ columns | `A.shape` |
| Addition | Same size, add entries | `A + B` |
| Scalar mult | Multiply all entries | `c * A` |
| Transpose | Flip rows ↔ columns | `A.T` |
| Matrix-vector | $(m×n)(n×1) = (m×1)$ | `A @ x` |
| Matrix-matrix | $(m×n)(n×p) = (m×p)$ | `A @ B` |
| Identity | $AI = IA = A$ | `np.eye(n)` |
| Non-commutative | $AB \neq BA$ in general | — |

---

## Common Mistakes

**Mistake 1: Getting matrix dimensions wrong in multiplication.**

$(2 \times 3) \cdot (2 \times 3)$: inner dims are 3 and 2 — they don't match. Undefined.

$(2 \times 3) \cdot (3 \times 4)$: inner dims are both 3 ✓. Result is $2 \times 4$.

**Mistake 2: Assuming $AB = BA$.**

Matrix multiplication is not commutative. Always track the order.

**Mistake 3: Confusing dot product with matrix multiplication.**

The dot product of two vectors gives a scalar. Matrix multiplication gives a matrix (or vector). The dot product is a special case: $\mathbf{u}^T \mathbf{v}$ is a $(1 \times n)(n \times 1) = (1 \times 1)$ matrix multiplication.

**Mistake 4: Forgetting that $(AB)^T = B^T A^T$.**

The transpose of a product reverses the order. This comes up constantly in gradient calculations.

---

## Practice Problems

### Easy

1. Given $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, compute $A^T$.

2. Compute: $\begin{pmatrix} 1 & 3 \\ 2 & 0 \end{pmatrix} + \begin{pmatrix} 4 & -1 \\ 0 & 5 \end{pmatrix}$

3. Compute: $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix} \begin{pmatrix} 4 \\ 1 \end{pmatrix}$

4. What is $I_3 \cdot \begin{pmatrix} 5 \\ -2 \\ 7 \end{pmatrix}$?

### Medium

5. Compute: $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} \begin{pmatrix} 5 & 6 \\ 7 & 8 \end{pmatrix}$

6. Is the product $(3 \times 4)(4 \times 2)$ defined? What size is the result?

7. Verify that $AB \neq BA$ for $A = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 3 \\ 1 & 0 \end{pmatrix}$.

8. A neural network layer has $W = \begin{pmatrix} 0.5 & -0.3 \\ 0.1 & 0.7 \end{pmatrix}$ and $\mathbf{b} = \begin{pmatrix} 0.1 \\ -0.2 \end{pmatrix}$. Compute the output for input $\mathbf{x} = \begin{pmatrix} 2 \\ 3 \end{pmatrix}$.

### Challenge

9. Show that for diagonal matrices $D_1 = \text{diag}(a, b)$ and $D_2 = \text{diag}(c, d)$, the product $D_1 D_2 = \text{diag}(ac, bd)$. Is diagonal matrix multiplication commutative?

10. A two-layer neural network computes $\mathbf{y} = W_2(W_1\mathbf{x} + \mathbf{b}_1) + \mathbf{b}_2$, with $W_1$ being $4 \times 3$, $W_2$ being $2 \times 4$, and $\mathbf{x}$ being $3 \times 1$. What are the sizes of $\mathbf{b}_1$, $\mathbf{b}_2$, and $\mathbf{y}$? How many total parameters (weights + biases) does this network have?

---

## Solutions

### Easy

1. $A^T = \begin{pmatrix} 1 & 3 \\ 2 & 4 \end{pmatrix}$

2. $\begin{pmatrix} 5 & 2 \\ 2 & 5 \end{pmatrix}$

3. $\begin{pmatrix} 2(4)+1(1) \\ 0(4)+3(1) \end{pmatrix} = \begin{pmatrix} 9 \\ 3 \end{pmatrix}$

4. $(5, -2, 7)^T$. The identity doesn't change anything.

### Medium

5. $\begin{pmatrix} 19 & 22 \\ 43 & 50 \end{pmatrix}$

6. Yes: inner dims both 4. Result is $3 \times 2$.

7. $AB = \begin{pmatrix} 0 & 3 \\ 1 & 6 \end{pmatrix}$, $BA = \begin{pmatrix} 6 & 3 \\ 1 & 0 \end{pmatrix}$. Different.

8. $W\mathbf{x} + \mathbf{b} = \begin{pmatrix} 0.5(2)-0.3(3) \\ 0.1(2)+0.7(3) \end{pmatrix} + \begin{pmatrix} 0.1 \\ -0.2 \end{pmatrix} = \begin{pmatrix} 0.1 \\ 2.3 \end{pmatrix} + \begin{pmatrix} 0.1 \\ -0.2 \end{pmatrix} = \begin{pmatrix} 0.2 \\ 2.1 \end{pmatrix}$

### Challenge

9. $D_1 D_2 = \begin{pmatrix} ac & 0 \\ 0 & bd \end{pmatrix}$. $D_2 D_1 = \begin{pmatrix} ca & 0 \\ 0 & db \end{pmatrix}$. Since $ac = ca$ and $bd = db$ (scalar multiplication is commutative), diagonal matrix multiplication **is** commutative. This is a special case.

10. $W_1\mathbf{x}$ is $(4 \times 3)(3 \times 1) = 4 \times 1$, so $\mathbf{b}_1$ is $4 \times 1$. $W_2(\cdots)$ is $(2 \times 4)(4 \times 1) = 2 \times 1$, so $\mathbf{b}_2$ is $2 \times 1$ and $\mathbf{y}$ is $2 \times 1$. Parameters: $W_1$ has $4 \times 3 = 12$, $\mathbf{b}_1$ has 4, $W_2$ has $2 \times 4 = 8$, $\mathbf{b}_2$ has 2. Total = $12 + 4 + 8 + 2 = 26$ parameters.

---

## Homework

Complete all practice problems.

**Coding lab:** Complete the Session 7 Python lab (provided separately).

**Watch:** "Essence of Linear Algebra — Chapter 3: Matrices and Linear Transformations" by 3Blue1Brown.

**Prepare for next session:** Systems of Linear Equations, Gaussian Elimination, Row Echelon Form, Review Quiz #2.
