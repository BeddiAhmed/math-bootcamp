"""
=============================================================================
 Session 7 — Python Lab: Matrix Fundamentals and Multiplication
 Mathematics Foundations for Computer Science & AI
 Week 2, Session 7
=============================================================================

 Requirements: pip install numpy matplotlib
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
import time

plt.rcParams.update({
    'figure.facecolor': '#0f1117', 'axes.facecolor': '#0f1117',
    'axes.edgecolor': '#333', 'axes.labelcolor': '#e0e0e0',
    'text.color': '#e0e0e0', 'xtick.color': '#888', 'ytick.color': '#888',
    'grid.color': '#222', 'grid.alpha': 0.5, 'font.size': 11,
})

CYAN = '#00d4ff'; ORANGE = '#ff6b35'; GREEN = '#00e676'
PINK = '#ff4081'; GOLD = '#ffd740'; PURPLE = '#b388ff'


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 1: Creating and Indexing Matrices                                  ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Creating and Indexing Matrices")
print("=" * 60)

# From a list of lists (each inner list = one row)
A = np.array([[1, 2, 3],
              [4, 5, 6]])

print(f"\nA =\n{A}")
print(f"Shape: {A.shape}  ({A.shape[0]} rows × {A.shape[1]} columns)")
print(f"Size: {A.size} elements")
print(f"Dimensions: {A.ndim}D array")

# Indexing: A[row, col] (0-indexed)
print(f"\nIndexing:")
print(f"  A[0, 0] = {A[0, 0]}  (row 0, col 0)")
print(f"  A[1, 2] = {A[1, 2]}  (row 1, col 2)")
print(f"  A[0, :] = {A[0, :]}  (entire row 0)")
print(f"  A[:, 1] = {A[:, 1]}  (entire column 1)")

# Special constructors
print(f"\n--- Special Matrices ---")
print(f"  np.zeros((2,3)) =\n{np.zeros((2,3))}\n")
print(f"  np.ones((2,2)) =\n{np.ones((2,2))}\n")
print(f"  np.eye(3) =\n{np.eye(3)}\n")
print(f"  np.diag([3, 5, 7]) =\n{np.diag([3, 5, 7])}\n")
print(f"  np.random.randn(2, 3) =\n{np.round(np.random.randn(2, 3), 3)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Matrix Arithmetic                                               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Matrix Arithmetic")
print("=" * 60)

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"\nA =\n{A}\n")
print(f"B =\n{B}\n")

print(f"A + B =\n{A + B}\n")
print(f"A - B =\n{A - B}\n")
print(f"3 * A =\n{3 * A}\n")

# Transpose
print(f"A^T =\n{A.T}\n")

C = np.array([[1, 2, 3], [4, 5, 6]])
print(f"C (2×3) =\n{C}")
print(f"C^T (3×2) =\n{C.T}\n")

# Symmetric matrix check
S = np.array([[2, 3], [3, 5]])
print(f"S =\n{S}")
print(f"S^T =\n{S.T}")
print(f"Symmetric (S = S^T)? {np.allclose(S, S.T)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Matrix–Vector Multiplication                                    ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 3: Matrix–Vector Multiplication")
print("=" * 60)

A = np.array([[2, 1],
              [0, 3],
              [-1, 2]])
x = np.array([4, 1])

result = A @ x
print(f"\nA =\n{A}\n")
print(f"x = {x}\n")
print(f"A @ x = {result}  (shape: {result.shape})")

# Row interpretation: each output = dot product of row with x
print(f"\n--- Row Interpretation (dot products) ---")
for i in range(A.shape[0]):
    row = A[i, :]
    dp = np.dot(row, x)
    print(f"  Row {i}: {row} · {x} = {dp}")

# Column interpretation: linear combination of columns
print(f"\n--- Column Interpretation (linear combination) ---")
col_combo = x[0] * A[:, 0] + x[1] * A[:, 1]
print(f"  {x[0]} · col0 + {x[1]} · col1")
print(f"  = {x[0]} · {A[:, 0]} + {x[1]} · {A[:, 1]}")
print(f"  = {x[0] * A[:, 0]} + {x[1] * A[:, 1]}")
print(f"  = {col_combo}")

# ✏️ EXERCISE 1:
# Compute A @ x where A = [[1, 0, 2], [3, 1, -1]] and x = [4, 1, 2]
# Expected: [8, 11]
print("\n--- Exercise 1 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: Matrix–Matrix Multiplication                                    ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 4: Matrix–Matrix Multiplication")
print("=" * 60)

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

C = A @ B
print(f"\nA =\n{A}\n\nB =\n{B}\n")
print(f"A @ B =\n{C}\n")

# Step by step
print(f"--- Step by step ---")
for i in range(2):
    for j in range(2):
        row_A = A[i, :]
        col_B = B[:, j]
        val = np.dot(row_A, col_B)
        print(f"  C[{i},{j}] = {row_A} · {col_B} = {val}")

# Size rule
print(f"\n--- Size Rule ---")
shapes = [((2, 3), (3, 4)), ((3, 2), (2, 5)), ((2, 3), (2, 3)), ((1, 4), (4, 1))]
for s1, s2 in shapes:
    inner_match = s1[1] == s2[0]
    result_shape = f"{s1[0]}×{s2[1]}" if inner_match else "UNDEFINED"
    symbol = "✓" if inner_match else "✗"
    print(f"  {s1} × {s2} → {result_shape}  {symbol}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: Non-Commutativity                                              ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 5: Non-Commutativity (AB ≠ BA)")
print("=" * 60)

A = np.array([[1, 2], [0, 1]])
B = np.array([[0, 1], [1, 0]])

AB = A @ B
BA = B @ A

print(f"\nA =\n{A}\n\nB =\n{B}\n")
print(f"AB =\n{AB}\n")
print(f"BA =\n{BA}\n")
print(f"AB == BA? {np.allclose(AB, BA)}  ← DIFFERENT!\n")

# But some special cases ARE commutative
print(f"--- Special commutative cases ---")

# Identity
I = np.eye(2)
print(f"  AI = IA? {np.allclose(A @ I, I @ A)}")

# Diagonal matrices
D1 = np.diag([2.0, 3.0])
D2 = np.diag([4.0, 5.0])
print(f"  D1·D2 = D2·D1? {np.allclose(D1 @ D2, D2 @ D1)}")

# Scalar multiples
print(f"  A·(3I) = (3I)·A? {np.allclose(A @ (3*I), (3*I) @ A)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: Neural Network Forward Pass                                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 6: Neural Network Forward Pass")
print("=" * 60)

def relu(x):
    """ReLU activation: max(0, x) element-wise."""
    return np.maximum(0, x)

def sigmoid(x):
    """Sigmoid activation: 1 / (1 + e^(-x))."""
    return 1 / (1 + np.exp(-x))

# Network: 3 inputs → 4 hidden → 2 output
np.random.seed(42)
W1 = np.random.randn(4, 3) * 0.5   # Layer 1: 3→4
b1 = np.zeros(4)
W2 = np.random.randn(2, 4) * 0.5   # Layer 2: 4→2
b2 = np.zeros(2)

x = np.array([1.0, 0.5, -0.3])     # One input

print(f"\n  Network architecture: 3 → 4 → 2")
print(f"  W1 shape: {W1.shape}, b1 shape: {b1.shape}")
print(f"  W2 shape: {W2.shape}, b2 shape: {b2.shape}")
print(f"  Input: {x}")

# Forward pass (step by step)
z1 = W1 @ x + b1
print(f"\n  Layer 1 pre-activation:  z1 = W1·x + b1 = {np.round(z1, 4)}")

a1 = relu(z1)
print(f"  Layer 1 post-activation: a1 = relu(z1) = {np.round(a1, 4)}")

z2 = W2 @ a1 + b2
print(f"  Layer 2 pre-activation:  z2 = W2·a1 + b2 = {np.round(z2, 4)}")

a2 = sigmoid(z2)
print(f"  Layer 2 post-activation: a2 = σ(z2) = {np.round(a2, 4)}")
print(f"\n  Output: {np.round(a2, 4)}")

# Parameter count
n_params = W1.size + b1.size + W2.size + b2.size
print(f"\n  Total parameters: {W1.size} + {b1.size} + {W2.size} + {b2.size} = {n_params}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: Batch Processing — The Power of Matrix Multiplication           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 7: Batch Processing")
print("=" * 60)

# Process a batch of 5 inputs at once
X_batch = np.array([
    [1.0,  0.5, -0.3],
    [0.2, -1.0,  0.8],
    [-0.5, 0.3,  0.1],
    [0.8,  0.8, -0.5],
    [-0.1, 0.0,  1.0],
])

print(f"\n  Batch of 5 inputs: X shape = {X_batch.shape}")
print(f"  Weight matrix: W1 shape = {W1.shape}")

# Process entire batch in one operation
# Note: for batch processing, we use X @ W.T (rows are inputs)
Z1_batch = X_batch @ W1.T + b1   # (5×3) @ (3×4) = (5×4)
A1_batch = relu(Z1_batch)
Z2_batch = A1_batch @ W2.T + b2  # (5×4) @ (4×2) = (5×2)
A2_batch = sigmoid(Z2_batch)

print(f"\n  Output shape: {A2_batch.shape} (5 inputs × 2 outputs)")
print(f"\n  All 5 outputs (one per row):")
for i in range(5):
    print(f"    Input {i+1}: {X_batch[i]} → Output: [{A2_batch[i, 0]:.4f}, {A2_batch[i, 1]:.4f}]")

# Timing: batch vs loop
print(f"\n--- Speed Comparison: Batch vs Loop ---")

big_batch = np.random.randn(1000, 3)

# Loop version
start = time.perf_counter()
for _ in range(100):
    results_loop = np.array([sigmoid(W2 @ relu(W1 @ x + b1) + b2) for x in big_batch])
loop_time = time.perf_counter() - start

# Batch version
start = time.perf_counter()
for _ in range(100):
    z = relu(big_batch @ W1.T + b1) @ W2.T + b2
    results_batch = sigmoid(z)
batch_time = time.perf_counter() - start

speedup = loop_time / batch_time
print(f"  Loop:  {loop_time:.3f}s")
print(f"  Batch: {batch_time:.3f}s")
print(f"  Speedup: {speedup:.1f}×  ← This is why GPUs use matrix multiplication!")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: Matrix as Transformation — Visualization                       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 8: Matrix as Transformation")
print("=" * 60)

fig, axes = plt.subplots(2, 3, figsize=(16, 10))

# Original grid points
t = np.linspace(-2, 2, 15)
grid_x, grid_y = np.meshgrid(t, t)
points = np.column_stack([grid_x.ravel(), grid_y.ravel()])

# Unit circle
theta = np.linspace(0, 2*np.pi, 100)
circle = np.column_stack([np.cos(theta), np.sin(theta)])

transforms = [
    ("Identity", np.eye(2)),
    ("Scale (2x, 0.5y)", np.array([[2, 0], [0, 0.5]])),
    ("Rotation (45°)", np.array([[np.cos(np.pi/4), -np.sin(np.pi/4)],
                                  [np.sin(np.pi/4), np.cos(np.pi/4)]])),
    ("Shear", np.array([[1, 0.5], [0, 1]])),
    ("Reflection (y-axis)", np.array([[-1, 0], [0, 1]])),
    ("Projection (onto x)", np.array([[1, 0], [0, 0]])),
]

for ax, (name, M) in zip(axes.flat, transforms):
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    # Transform points
    transformed = points @ M.T
    t_circle = circle @ M.T

    # Original (faint)
    ax.scatter(points[:, 0], points[:, 1], c='#333', s=5, zorder=2)
    ax.plot(circle[:, 0], circle[:, 1], color='#444', linewidth=1)

    # Transformed
    ax.scatter(transformed[:, 0], transformed[:, 1], c=CYAN, s=8, alpha=0.7, zorder=3)
    ax.plot(t_circle[:, 0], t_circle[:, 1], color=ORANGE, linewidth=2)

    # Basis vectors (transformed)
    e1_t = M @ np.array([1, 0])
    e2_t = M @ np.array([0, 1])
    ax.annotate('', xy=e1_t, xytext=(0,0),
                arrowprops=dict(arrowstyle='->', color=GREEN, lw=2))
    ax.annotate('', xy=e2_t, xytext=(0,0),
                arrowprops=dict(arrowstyle='->', color=PINK, lw=2))

    det = np.linalg.det(M)
    ax.set_title(f"{name}\ndet = {det:.2f}", fontsize=11, fontweight='bold')

plt.suptitle("Matrices as Transformations: How They Reshape Space",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig1_transformations.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_transformations.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 9: Composition — Applying Multiple Transformations                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 9: Composition of Transformations")
print("=" * 60)

# Rotation by 30°
angle = np.pi / 6
R = np.array([[np.cos(angle), -np.sin(angle)],
              [np.sin(angle),  np.cos(angle)]])

# Scale by (2, 0.5)
S = np.array([[2, 0], [0, 0.5]])

# Rotate then scale: S @ R
SR = S @ R

# Scale then rotate: R @ S
RS = R @ S

print(f"\n  R (rotate 30°) =\n  {np.round(R, 3)}\n")
print(f"  S (scale 2x, 0.5y) =\n  {S}\n")
print(f"  SR (rotate then scale) =\n  {np.round(SR, 3)}\n")
print(f"  RS (scale then rotate) =\n  {np.round(RS, 3)}\n")
print(f"  SR == RS? {np.allclose(SR, RS)}  ← Order matters!\n")

# Visualize
fig, axes = plt.subplots(1, 3, figsize=(16, 5))

v = np.array([1.5, 1.0])

for ax, (name, M, color) in zip(axes, [
    ("Rotate then Scale (SR)", SR, CYAN),
    ("Scale then Rotate (RS)", RS, ORANGE),
    ("Just Rotate (R)", R, GREEN),
]):
    ax.set_xlim(-4, 4)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    t_circle = circle @ M.T
    ax.plot(circle[:, 0], circle[:, 1], color='#444', linewidth=1)
    ax.plot(t_circle[:, 0], t_circle[:, 1], color=color, linewidth=2)

    # Transform v
    tv = M @ v
    ax.annotate('', xy=v, xytext=(0,0),
                arrowprops=dict(arrowstyle='->', color='#666', lw=1.5))
    ax.annotate('', xy=tv, xytext=(0,0),
                arrowprops=dict(arrowstyle='->', color=color, lw=2.5))
    ax.text(v[0]+0.1, v[1]+0.1, 'v', color='#888', fontsize=11)
    ax.text(tv[0]+0.1, tv[1]+0.1, 'Mv', color=color, fontsize=11, fontweight='bold')

    ax.set_title(name, fontsize=11, fontweight='bold', color=color)

plt.suptitle("AB ≠ BA: Transformation Order Matters",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig2_composition.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_composition.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 10: Transpose Product Rule                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 10: The Transpose Product Rule (AB)^T = B^T A^T")
print("=" * 60)

A = np.array([[1, 2], [3, 4], [5, 6]])   # 3×2
B = np.array([[7, 8, 9], [10, 11, 12]])   # 2×3

AB = A @ B              # 3×3
AB_T = (A @ B).T        # Transpose of product
BT_AT = B.T @ A.T       # Product of transposes (reversed)

print(f"\nA (3×2) =\n{A}\n")
print(f"B (2×3) =\n{B}\n")
print(f"(AB)^T =\n{AB_T}\n")
print(f"B^T A^T =\n{BT_AT}\n")
print(f"(AB)^T == B^T A^T? {np.allclose(AB_T, BT_AT)} ✓")
print(f"\n  Notice: the ORDER REVERSES. This is critical for backpropagation.")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS EXERCISES                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 2: Matrix Multiplication by Hand
  Compute A @ B where:
    A = [[2, 0, 1], [1, 3, 2]]  (2×3)
    B = [[1, 4], [0, 1], [3, 2]]  (3×2)
  Expected result shape: 2×2
  Do it manually first, then verify with NumPy.

✏️ EXERCISE 3: Three-Layer Network
  Build a 3-layer network: 5 inputs → 8 hidden → 4 hidden → 2 outputs.
  1. Create random weight matrices W1, W2, W3 with correct shapes.
  2. Compute the forward pass for x = [1, 0, -1, 0.5, 0.3].
  3. Use ReLU after layers 1 and 2, sigmoid after layer 3.
  4. How many total parameters does this network have?

✏️ EXERCISE 4: Image as Matrix
  Create a 10×10 "image" matrix with a white cross on a black background.
  (Hint: set the middle row and middle column to 255, rest to 0)
  Display it with plt.imshow(img, cmap='gray').

✏️ EXERCISE 5: Verify Non-Commutativity
  Generate two random 3×3 matrices. Compute AB and BA.
  Are they equal? Compute ||AB - BA|| (the Frobenius norm of the difference).
  Repeat 1000 times. How often are they equal (within tolerance)?
""")

print("\n" + "=" * 60)
print("  Lab complete! Matrices are the language of ML/AI.")
print("  Every neural network is built from matrix operations.")
print("=" * 60)
