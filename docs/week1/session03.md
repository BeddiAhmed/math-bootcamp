# Lecture 3 — Cross Product, Lines, and Planes

| 📅 Date | June 10, 2026 |
|---------|--------------|

## Lecture 3: Cross Product, Lines in Space, Planes in Space, and Geometric Interpretation

**Course:** Mathematics Foundations for Computer Science & AI

**Week:** 1

**Session:** 3 of 24

**Duration:** 90 Minutes

**Prerequisites:** Session 1 — Vectors and Geometry, Session 2 — Dot Product and Similarity

---

## Learning Objectives

By the end of this session, you should be able to:

✓ Compute the cross product of two 3D vectors

✓ Interpret the cross product geometrically (area, perpendicularity, right-hand rule)

✓ Represent lines in 2D and 3D using parametric and vector forms

✓ Derive the equation of a plane from a normal vector and a point

✓ Determine whether points lie on a line or plane

✓ Explain how cross products and planes appear in computer graphics, physics simulations, and 3D applications

---

## Why Are We Learning This?

In Session 2, the dot product answered: *how similar are two vectors?*

The cross product answers a completely different question:

> **What direction is perpendicular to both vectors, and how much area do they span?**

This is fundamental to:

- **Computer graphics:** Every surface in a 3D game has a normal vector (computed by cross product) that determines how light bounces off it.
- **3D printing and CAD:** Mesh surfaces are defined by triangles; the cross product determines which way each triangle faces.
- **Physics engines:** Torque, angular momentum, and magnetic force all use cross products.
- **Robotics:** Determining orientation and rotation axes.

Lines and planes extend our geometric toolkit from points and arrows to the surfaces and paths that make up 3D worlds.

---

## Connection to the Big Picture

| Concept | Where It Appears |
|---------|-----------------|
| Cross product | Surface normals in graphics, torque in physics |
| Normal vectors | Plane equations, lighting/shading in 3D rendering |
| Parametric lines | Ray tracing, animation paths, robot trajectories |
| Plane equations | Collision detection, clipping planes in rendering |
| Area computation | Mesh processing, finite element analysis |

---

## Part 1: The Cross Product

### Key Difference from the Dot Product

| | Dot Product | Cross Product |
|--|------------|---------------|
| Input | Two vectors (any dimension) | Two vectors (**3D only**) |
| Output | **Scalar** (a number) | **Vector** (perpendicular to both inputs) |
| Measures | Similarity / alignment | Perpendicular direction and area |
| Notation | $\mathbf{u} \cdot \mathbf{v}$ | $\mathbf{u} \times \mathbf{v}$ |

### Definition

Given two 3D vectors:

$$\mathbf{u} = (u_1, u_2, u_3), \quad \mathbf{v} = (v_1, v_2, v_3)$$

The cross product is:

$$\mathbf{u} \times \mathbf{v} = \begin{pmatrix} u_2 v_3 - u_3 v_2 \\ u_3 v_1 - u_1 v_3 \\ u_1 v_2 - u_2 v_1 \end{pmatrix}$$

### Memory Aid: The Determinant Method

Think of the cross product as the determinant of a 3×3 matrix with the unit vectors $\hat{i}, \hat{j}, \hat{k}$ in the first row:

$$\mathbf{u} \times \mathbf{v} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ u_1 & u_2 & u_3 \\ v_1 & v_2 & v_3 \end{vmatrix}$$

Expanding along the first row:

$$= \hat{i}(u_2 v_3 - u_3 v_2) - \hat{j}(u_1 v_3 - u_3 v_1) + \hat{k}(u_1 v_2 - u_2 v_1)$$

Notice the **minus sign** on the $\hat{j}$ component. This is the most common source of errors.

### Example 1: Basic Cross Product

$$\mathbf{u} = (1, 2, 3), \quad \mathbf{v} = (4, 5, 6)$$

**i-component:** $(2)(6) - (3)(5) = 12 - 15 = -3$

**j-component:** $-[(1)(6) - (3)(4)] = -(6 - 12) = 6$

**k-component:** $(1)(5) - (2)(4) = 5 - 8 = -3$

$$\mathbf{u} \times \mathbf{v} = (-3, 6, -3)$$

**Verify perpendicularity:**

$$\mathbf{u} \cdot (\mathbf{u} \times \mathbf{v}) = (1)(-3) + (2)(6) + (3)(-3) = -3 + 12 - 9 = 0 \quad \checkmark$$

$$\mathbf{v} \cdot (\mathbf{u} \times \mathbf{v}) = (4)(-3) + (5)(6) + (6)(-3) = -12 + 30 - 18 = 0 \quad \checkmark$$

The result is perpendicular to both input vectors. This is always true.

### Example 2: Standard Basis Vectors

$$\hat{i} \times \hat{j} = (1,0,0) \times (0,1,0)$$

**i-component:** $(0)(0) - (0)(1) = 0$

**j-component:** $-[(1)(0) - (0)(0)] = 0$

**k-component:** $(1)(1) - (0)(0) = 1$

$$\hat{i} \times \hat{j} = (0, 0, 1) = \hat{k}$$

This is the **right-hand rule** in action: $\hat{i} \times \hat{j} = \hat{k}$.

---

## Part 2: Geometric Interpretation

### The Right-Hand Rule

To find the direction of $\mathbf{u} \times \mathbf{v}$:

1. Point your fingers along $\mathbf{u}$.
2. Curl them toward $\mathbf{v}$.
3. Your thumb points in the direction of $\mathbf{u} \times \mathbf{v}$.

### Anti-Commutativity

**Critical property:** Swapping the order flips the sign.

$$\mathbf{u} \times \mathbf{v} = -(\mathbf{v} \times \mathbf{u})$$

This is different from the dot product, which is commutative ($\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$).

### Magnitude = Area of the Parallelogram

The magnitude of the cross product equals the area of the parallelogram formed by the two vectors:

$$\|\mathbf{u} \times \mathbf{v}\| = \|\mathbf{u}\| \cdot \|\mathbf{v}\| \cdot \sin(\theta)$$

where $\theta$ is the angle between $\mathbf{u}$ and $\mathbf{v}$.

**Half this value gives the area of the triangle** formed by the two vectors:

$$A_{\text{triangle}} = \frac{1}{2}\|\mathbf{u} \times \mathbf{v}\|$$

### Example 3: Area Computation

Find the area of the parallelogram spanned by:

$$\mathbf{u} = (3, 0, 0), \quad \mathbf{v} = (0, 4, 0)$$

$$\mathbf{u} \times \mathbf{v} = (0 \cdot 0 - 0 \cdot 4,\; 0 \cdot 0 - 3 \cdot 0,\; 3 \cdot 4 - 0 \cdot 0) = (0, 0, 12)$$

$$\|\mathbf{u} \times \mathbf{v}\| = 12$$

The parallelogram has area 12. The triangle has area 6.

This makes intuitive sense: a 3×4 rectangle has area 12.

### When Is the Cross Product Zero?

$\mathbf{u} \times \mathbf{v} = \mathbf{0}$ when:

- Either vector is the zero vector.
- The vectors are **parallel** (point in the same or opposite directions).

Parallel means $\sin(\theta) = 0$, i.e., $\theta = 0°$ or $180°$.

Compare with the dot product: $\mathbf{u} \cdot \mathbf{v} = 0$ when vectors are **perpendicular**.

| Condition | Dot product | Cross product |
|-----------|------------|---------------|
| Perpendicular ($\theta = 90°$) | $= 0$ | Maximum magnitude |
| Parallel ($\theta = 0°$ or $180°$) | Maximum magnitude | $= \mathbf{0}$ |

### Properties of the Cross Product

| Property | Statement |
|----------|-----------|
| Anti-commutative | $\mathbf{u} \times \mathbf{v} = -(\mathbf{v} \times \mathbf{u})$ |
| Distributive | $\mathbf{u} \times (\mathbf{v} + \mathbf{w}) = \mathbf{u} \times \mathbf{v} + \mathbf{u} \times \mathbf{w}$ |
| Scalar multiplication | $(c\mathbf{u}) \times \mathbf{v} = c(\mathbf{u} \times \mathbf{v})$ |
| Self cross product | $\mathbf{u} \times \mathbf{u} = \mathbf{0}$ (a vector is parallel to itself) |
| **Not** associative | $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) \neq (\mathbf{u} \times \mathbf{v}) \times \mathbf{w}$ in general |

---

## Part 3: Lines in Space

### Why Lines Matter

Lines appear everywhere in CS:

- **Ray tracing:** Every pixel on screen shoots a ray (a line) into the 3D scene.
- **Animation:** Object trajectories are parametric curves (lines are the simplest case).
- **Collision detection:** Does a bullet's path (line) intersect an object?

### Parametric Form of a Line

A line through point $P_0$ in direction $\mathbf{d}$ is:

$$\mathbf{r}(t) = P_0 + t\mathbf{d}, \quad t \in \mathbb{R}$$

where $t$ is a parameter that sweeps along the line.

**In component form (3D):**

$$x = x_0 + t \cdot d_x$$

$$y = y_0 + t \cdot d_y$$

$$z = z_0 + t \cdot d_z$$

### Example 4: Line Through a Point

Find the parametric equation of the line through $P_0 = (1, 2, 3)$ with direction $\mathbf{d} = (2, -1, 4)$.

$$\mathbf{r}(t) = (1, 2, 3) + t(2, -1, 4) = (1 + 2t,\; 2 - t,\; 3 + 4t)$$

Some points on this line:

| $t$ | Point |
|-----|-------|
| $0$ | $(1, 2, 3)$ — the starting point |
| $1$ | $(3, 1, 7)$ |
| $-1$ | $(-1, 3, -1)$ |
| $0.5$ | $(2, 1.5, 5)$ |

### Example 5: Line Through Two Points

Find the line through $A = (1, 0, 2)$ and $B = (4, 3, -1)$.

**Step 1:** Find the direction vector.

$$\mathbf{d} = B - A = (4-1, 3-0, -1-2) = (3, 3, -3)$$

**Step 2:** Write the parametric form.

$$\mathbf{r}(t) = (1, 0, 2) + t(3, 3, -3)$$

At $t = 0$ we get point $A$. At $t = 1$ we get point $B$.

### Ray Tracing Connection

In ray tracing, a ray starts at the camera position $\mathbf{e}$ and passes through a pixel location to create direction $\mathbf{d}$:

$$\mathbf{r}(t) = \mathbf{e} + t\mathbf{d}, \quad t \geq 0$$

The constraint $t \geq 0$ makes this a **ray** (half-line) rather than a full line. The renderer finds the smallest positive $t$ where the ray hits an object — that's the closest visible surface.

---

## Part 4: Planes in Space

### Defining a Plane

A plane is defined by:

1. A point $P_0 = (x_0, y_0, z_0)$ on the plane.
2. A **normal vector** $\mathbf{n} = (a, b, c)$ perpendicular to the plane.

### The Plane Equation

A point $P = (x, y, z)$ lies on the plane if and only if:

$$\mathbf{n} \cdot (P - P_0) = 0$$

Expanding:

$$a(x - x_0) + b(y - y_0) + c(z - z_0) = 0$$

This simplifies to the standard form:

$$ax + by + cz = d$$

where $d = ax_0 + by_0 + cz_0$.

### Why This Works

The vector $P - P_0$ lies entirely within the plane (it connects two points on the plane). The normal $\mathbf{n}$ is perpendicular to the plane. So $\mathbf{n} \cdot (P - P_0) = 0$ — the dot product of perpendicular vectors is zero.

This directly uses what we learned in Session 2.

### Example 6: Finding a Plane Equation

Find the equation of the plane through $P_0 = (1, 2, 3)$ with normal $\mathbf{n} = (2, -1, 5)$.

$$2(x - 1) + (-1)(y - 2) + 5(z - 3) = 0$$

$$2x - 2 - y + 2 + 5z - 15 = 0$$

$$2x - y + 5z = 15$$

**Verify:** Does $P_0 = (1, 2, 3)$ satisfy this? $2(1) - 2 + 5(3) = 2 - 2 + 15 = 15$ ✓

### Example 7: Finding the Normal from the Equation

Given the plane $3x + 4y - z = 7$, what is the normal vector?

$$\mathbf{n} = (3, 4, -1)$$

The coefficients of $x$, $y$, and $z$ directly give the normal vector. This is always true.

### Example 8: Plane Through Three Points Using the Cross Product

Find the equation of the plane through:

$$A = (1, 0, 0), \quad B = (0, 1, 0), \quad C = (0, 0, 1)$$

**Step 1:** Find two vectors in the plane.

$$\overrightarrow{AB} = B - A = (-1, 1, 0)$$

$$\overrightarrow{AC} = C - A = (-1, 0, 1)$$

**Step 2:** Find the normal by cross product.

$$\mathbf{n} = \overrightarrow{AB} \times \overrightarrow{AC}$$

**i:** $(1)(1) - (0)(0) = 1$

**j:** $-[(-1)(1) - (0)(-1)] = -(-1) = 1$

**k:** $(-1)(0) - (1)(-1) = 1$

$$\mathbf{n} = (1, 1, 1)$$

**Step 3:** Use point $A$ to write the equation.

$$1(x - 1) + 1(y - 0) + 1(z - 0) = 0$$

$$x + y + z = 1$$

**Verify all three points:**
- $A$: $1 + 0 + 0 = 1$ ✓
- $B$: $0 + 1 + 0 = 1$ ✓
- $C$: $0 + 0 + 1 = 1$ ✓

This is one of the most important applications of the cross product: computing the normal to a surface defined by three points.

---

## Part 5: Distance from a Point to a Plane

### Formula

The distance from point $Q = (x_1, y_1, z_1)$ to the plane $ax + by + cz = d$ is:

$$\text{distance} = \frac{|ax_1 + by_1 + cz_1 - d|}{\sqrt{a^2 + b^2 + c^2}}$$

### Example 9

Distance from $Q = (3, 1, -2)$ to the plane $2x - y + 2z = 4$:

$$\text{distance} = \frac{|2(3) - 1 + 2(-2) - 4|}{\sqrt{4 + 1 + 4}} = \frac{|6 - 1 - 4 - 4|}{3} = \frac{|-3|}{3} = 1$$

---

## Part 6: Applications in Computer Graphics

### Surface Normals and Lighting

In 3D graphics, every triangle on a mesh has a **surface normal** computed via the cross product. This normal determines how the surface interacts with light.

**Flat shading:** For a triangle with vertices $A$, $B$, $C$:

$$\mathbf{n} = (B - A) \times (C - A)$$

$$\hat{\mathbf{n}} = \frac{\mathbf{n}}{\|\mathbf{n}\|}$$

The brightness of the surface depends on:

$$\text{brightness} = \max(0,\; \hat{\mathbf{n}} \cdot \hat{\mathbf{L}})$$

where $\hat{\mathbf{L}}$ is the direction toward the light source. This is the **Lambertian shading model** — it combines the cross product (to find the normal) with the dot product (to compute lighting).

### Backface Culling

In real-time rendering, roughly half of all triangles face away from the camera and don't need to be drawn. The test:

$$\hat{\mathbf{n}} \cdot \hat{\mathbf{V}} < 0 \implies \text{triangle faces away} \implies \text{skip it}$$

where $\hat{\mathbf{V}}$ is the direction from the surface to the camera.

This halves the rendering workload — made possible by the cross product.

### Collision Detection

To check if a ray hits a plane:

1. Compute $\mathbf{n} \cdot \mathbf{d}$ (normal dot ray direction).
2. If this is zero, the ray is parallel to the plane (no hit).
3. Otherwise, solve for $t$ where the ray intersects:

$$t = \frac{\mathbf{n} \cdot (P_0 - \mathbf{e})}{\mathbf{n} \cdot \mathbf{d}}$$

If $t > 0$, the intersection is in front of the ray origin.

---

## Key Concepts Summary

| Concept | Key Formula | Output |
|---------|------------|--------|
| Cross product | $\mathbf{u} \times \mathbf{v} = (u_2v_3 - u_3v_2,\; u_3v_1 - u_1v_3,\; u_1v_2 - u_2v_1)$ | 3D vector |
| Parallelogram area | $\|\mathbf{u} \times \mathbf{v}\|$ | Scalar |
| Triangle area | $\frac{1}{2}\|\mathbf{u} \times \mathbf{v}\|$ | Scalar |
| Parametric line | $\mathbf{r}(t) = P_0 + t\mathbf{d}$ | Point for each $t$ |
| Plane equation | $\mathbf{n} \cdot (P - P_0) = 0$ or $ax + by + cz = d$ | True/false for each point |
| Surface normal | $\mathbf{n} = (B-A) \times (C-A)$ | Perpendicular to triangle |

---

## Common Mistakes

**Mistake 1: Forgetting the minus sign on the j-component.**

The cross product formula has a **negative** sign on the middle component.

$$\mathbf{u} \times \mathbf{v} = (u_2v_3 - u_3v_2,\; \mathbf{-(}u_1v_3 - u_3v_1\mathbf{)},\; u_1v_2 - u_2v_1)$$

Incorrect: $(u_1v_3 - u_3v_1)$ for the j-component ✗

Correct: $-(u_1v_3 - u_3v_1)$ or equivalently $(u_3v_1 - u_1v_3)$ ✓

**Mistake 2: Trying to compute a cross product in 2D.**

The cross product is only defined for 3D vectors. If you have 2D vectors, you can embed them in 3D by setting $z = 0$:

$(a, b) \to (a, b, 0)$

The cross product will point entirely in the $z$-direction: $(0, 0, a_1b_2 - a_2b_1)$.

**Mistake 3: Assuming cross product is commutative.**

$\mathbf{u} \times \mathbf{v} \neq \mathbf{v} \times \mathbf{u}$. They are negatives of each other.

**Mistake 4: Confusing the normal vector with a point on the plane.**

The normal $\mathbf{n} = (a, b, c)$ gives the direction perpendicular to the plane. It is not a point on the plane unless by coincidence.

---

## Practice Problems

### Easy

1. Compute $\mathbf{u} \times \mathbf{v}$ where $\mathbf{u} = (1, 0, 0)$ and $\mathbf{v} = (0, 1, 0)$.

2. Compute $\mathbf{u} \times \mathbf{v}$ where $\mathbf{u} = (2, 3, 1)$ and $\mathbf{v} = (1, -1, 2)$.

3. Find the area of the parallelogram spanned by $(1, 0, 3)$ and $(2, 1, 0)$.

4. Write the parametric equation of the line through $(2, -1, 5)$ with direction $(1, 3, -2)$.

### Medium

5. Find the equation of the plane through $(1, 1, 1)$ with normal $(2, -3, 1)$.

6. Find the equation of the plane through the points $A = (2, 0, 0)$, $B = (0, 3, 0)$, $C = (0, 0, 6)$.

7. Does the point $(1, 1, 1)$ lie on the plane $2x + 3y - z = 4$?

8. Find the line through $A = (1, 2, 3)$ and $B = (4, 0, -1)$. What point is at $t = 0.5$?

### Challenge

9. A triangle has vertices $P = (0,0,0)$, $Q = (3,0,0)$, $R = (0,4,0)$. Compute its area using the cross product. Verify against the formula $\frac{1}{2} \cdot \text{base} \cdot \text{height}$.

10. A light source is at direction $\hat{\mathbf{L}} = (0, 0, 1)$ (directly above). A triangle has vertices $A = (0,0,0)$, $B = (1,0,0)$, $C = (0,1,1)$. Compute the surface normal, normalize it, and calculate the Lambertian brightness $\max(0, \hat{\mathbf{n}} \cdot \hat{\mathbf{L}})$.

---

## Solutions to Practice Problems

### Easy

1. $(0 \cdot 0 - 0 \cdot 1,\; 0 \cdot 0 - 1 \cdot 0,\; 1 \cdot 1 - 0 \cdot 0) = (0, 0, 1) = \hat{k}$

2. **i:** $(3)(2) - (1)(-1) = 7$. **j:** $-[(2)(2) - (1)(1)] = -3$. **k:** $(2)(-1) - (3)(1) = -5$. Answer: $(7, -3, -5)$

3. Cross product of $(1,0,3)$ and $(2,1,0)$: **i:** $0-3 = -3$, **j:** $-(0-6) = 6$, **k:** $1-0 = 1$. Result: $(-3, 6, 1)$. Area $= \sqrt{9+36+1} = \sqrt{46} \approx 6.78$

4. $\mathbf{r}(t) = (2 + t,\; -1 + 3t,\; 5 - 2t)$

### Medium

5. $2(x-1) - 3(y-1) + 1(z-1) = 0 \implies 2x - 3y + z = 0$

6. $\overrightarrow{AB} = (-2, 3, 0)$, $\overrightarrow{AC} = (-2, 0, 6)$. Cross product: **i:** $18-0=18$, **j:** $-(−12-0)=12$, **k:** $0-(-6)=6$. Normal: $(18, 12, 6)$, simplify to $(3, 2, 1)$. Using point $A$: $3(x-2) + 2y + z = 0 \implies 3x + 2y + z = 6$.

7. $2(1) + 3(1) - 1 = 4$ ✓ Yes.

8. Direction: $(3, -2, -4)$. Line: $\mathbf{r}(t) = (1+3t,\; 2-2t,\; 3-4t)$. At $t = 0.5$: $(2.5, 1, 1)$.

### Challenge

9. $\overrightarrow{PQ} = (3,0,0)$, $\overrightarrow{PR} = (0,4,0)$. Cross product: $(0, 0, 12)$. $\|\text{cross}\| = 12$. Triangle area $= 6$. Check: $\frac{1}{2}(3)(4) = 6$ ✓

10. $\overrightarrow{AB} = (1,0,0)$, $\overrightarrow{AC} = (0,1,1)$. Cross product: **i:** $0-0=0$, **j:** $-(1-0)=-1$, **k:** $1-0=1$. Normal: $(0, -1, 1)$. $\|\mathbf{n}\| = \sqrt{2}$. Unit normal: $(0, -1/\sqrt{2}, 1/\sqrt{2})$. Brightness $= \max(0, (0)(0) + (-1/\sqrt{2})(0) + (1/\sqrt{2})(1)) = 1/\sqrt{2} \approx 0.707$. The surface receives about 71% of maximum light.

---

## Reflection Questions

1. Why does the cross product only work in 3D? (Hint: how many perpendicular directions exist in 2D vs 3D?)

2. How does the cross product + dot product together give a complete "toolkit" for understanding the relationship between two 3D vectors?

3. Why is the order of vertices important when computing a triangle's normal in computer graphics?

4. If you wanted to check whether four points are coplanar, how would you use the cross product and dot product?

---

## Homework

Complete all practice problems (check your work against the solutions).

**Coding lab:** Complete the Python lab for Session 3 (provided separately).

**Watch:** "Essence of Linear Algebra — Chapter 11: Cross Products" by 3Blue1Brown.

**Prepare for next session:** Vector-Valued Functions, Parametric Curves, Velocity and Acceleration.
