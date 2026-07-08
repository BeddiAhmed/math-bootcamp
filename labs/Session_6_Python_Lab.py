"""
=============================================================================
 Session 6 — Python Lab: Basis, Dimension, and Change of Basis
 Mathematics Foundations for Computer Science & AI
 Week 2, Session 6
=============================================================================

 Requirements: pip install numpy matplotlib
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

plt.rcParams.update({
    'figure.facecolor': '#0f1117', 'axes.facecolor': '#0f1117',
    'axes.edgecolor': '#333', 'axes.labelcolor': '#e0e0e0',
    'text.color': '#e0e0e0', 'xtick.color': '#888', 'ytick.color': '#888',
    'grid.color': '#222', 'grid.alpha': 0.5, 'font.size': 11,
})

CYAN = '#00d4ff'; ORANGE = '#ff6b35'; GREEN = '#00e676'
PINK = '#ff4081'; GOLD = '#ffd740'; PURPLE = '#b388ff'


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 1: Verifying a Basis                                               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Verifying a Basis")
print("=" * 60)

def is_basis(vectors, space_dim):
    """Check if vectors form a basis for R^space_dim.
    Requires: exactly space_dim vectors, all linearly independent.
    """
    if len(vectors) != space_dim:
        return False, f"Need {space_dim} vectors, got {len(vectors)}"
    M = np.column_stack(vectors)
    rank = np.linalg.matrix_rank(M)
    if rank < space_dim:
        return False, f"Rank {rank} < {space_dim} (dependent)"
    return True, "Independent and correct count"

test_sets = [
    ("Standard R²",    [(1,0), (0,1)],           2),
    ("Non-standard R²", [(1,1), (1,-1)],         2),
    ("Parallel R²",    [(1,2), (2,4)],           2),
    ("Too many R²",    [(1,0), (0,1), (1,1)],   2),
    ("Standard R³",    [(1,0,0), (0,1,0), (0,0,1)], 3),
    ("Custom R³",      [(1,0,1), (0,1,1), (1,1,0)], 3),
    ("Dependent R³",   [(1,0,0), (0,1,0), (1,1,0)], 3),
]

print()
for name, vecs, dim in test_sets:
    vecs_np = [np.array(v, dtype=float) for v in vecs]
    result, reason = is_basis(vecs_np, dim)
    symbol = "✓" if result else "✗"
    print(f"  {symbol} {name:20s} → {'BASIS' if result else 'NOT basis'} ({reason})")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Finding Coordinates in a Basis                                  ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Finding Coordinates in a Basis")
print("=" * 60)

def find_coordinates(v, basis_vectors):
    """Find coordinates of v in the given basis.
    Solves: P @ coords = v where P has basis vectors as columns.
    """
    P = np.column_stack(basis_vectors)
    coords = np.linalg.solve(P, v)
    return coords

# Standard basis (trivial case)
v = np.array([3.0, 5.0])
std_basis = [np.array([1, 0]), np.array([0, 1])]
coords_std = find_coordinates(v, std_basis)
print(f"\nv = {v}")
print(f"  Standard basis coords: {coords_std}  (same as the vector!)")

# Non-standard basis
B = [np.array([1.0, 1.0]), np.array([1.0, -1.0])]
coords_B = find_coordinates(v, B)
print(f"  Basis B = {{(1,1), (1,-1)}} coords: {coords_B}")
print(f"  Verify: {coords_B[0]}·(1,1) + {coords_B[1]}·(1,-1) = "
      f"{coords_B[0]*B[0] + coords_B[1]*B[1]}")

# Another vector
v2 = np.array([4.0, 2.0])
coords_v2 = find_coordinates(v2, B)
print(f"\nv = {v2}")
print(f"  Basis B coords: {coords_v2}")
print(f"  Verify: {coords_v2[0]}·(1,1) + {coords_v2[1]}·(1,-1) = "
      f"{coords_v2[0]*B[0] + coords_v2[1]*B[1]}")

# ✏️ EXERCISE 1:
# Find the coordinates of v = (7, 8) in basis B = {(2,1), (1,3)}.
# Expected: (2.6, 1.8)
print("\n--- Exercise 1 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Visualizing the Same Vector in Different Bases                  ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 3: Visualizing Change of Basis")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(17, 5.5))

v = np.array([3.0, 1.0])

bases = [
    {"name": "Standard Basis", "vecs": [np.array([1,0]), np.array([0,1])],
     "colors": [CYAN, ORANGE]},
    {"name": "Rotated Basis", "vecs": [np.array([1,1])/np.sqrt(2), np.array([-1,1])/np.sqrt(2)],
     "colors": [GREEN, PURPLE]},
    {"name": "Skewed Basis", "vecs": [np.array([2,1]), np.array([0.5,1.5])],
     "colors": [GOLD, PINK]},
]

for ax, basis in zip(axes, bases):
    ax.set_xlim(-2, 5)
    ax.set_ylim(-2, 4)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    b_vecs = basis["vecs"]
    colors = basis["colors"]
    coords = find_coordinates(v, b_vecs)

    # Draw basis vectors
    for bv, c in zip(b_vecs, colors):
        ax.annotate('', xy=bv, xytext=(0, 0),
                    arrowprops=dict(arrowstyle='->', color=c, lw=2, alpha=0.6))

    # Draw coordinate grid lines (extended basis directions)
    for bv, c in zip(b_vecs, colors):
        for t in np.linspace(-5, 5, 11):
            start = t * bv - 5 * b_vecs[1 if bv is b_vecs[0] else 0]
            end = t * bv + 5 * b_vecs[1 if bv is b_vecs[0] else 0]
            # Actually just draw the scaled basis direction lines through v's decomposition
        # Extended lines through origin
        for t in np.linspace(-3, 3, 50):
            pt = t * bv
            if -2 < pt[0] < 5 and -2 < pt[1] < 4:
                ax.plot(pt[0], pt[1], '.', color=c, alpha=0.1, markersize=2)

    # Draw the decomposition: scaled basis vectors tip-to-tail
    sv1 = coords[0] * b_vecs[0]
    sv2 = coords[1] * b_vecs[1]
    ax.annotate('', xy=sv1, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=colors[0], lw=1.8))
    ax.annotate('', xy=sv1 + sv2, xytext=sv1,
                arrowprops=dict(arrowstyle='->', color=colors[1], lw=1.8))

    # Draw the vector itself
    ax.annotate('', xy=v, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color='white', lw=2.5))
    ax.plot(*v, 'o', color='white', markersize=8, zorder=5)

    ax.set_title(f"{basis['name']}\nCoords: ({coords[0]:.2f}, {coords[1]:.2f})",
                 fontsize=11, fontweight='bold')

plt.suptitle(f"Same Vector v = (3, 1) in Three Different Bases",
             fontsize=14, fontweight='bold', y=1.02, color='white')
plt.tight_layout()
plt.savefig("fig1_change_of_basis.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_change_of_basis.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: The Change-of-Basis Matrix                                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 4: The Change-of-Basis Matrix")
print("=" * 60)

# Basis B
b1 = np.array([1.0, 1.0])
b2 = np.array([1.0, -1.0])

# P: columns are the basis vectors
P = np.column_stack([b1, b2])
P_inv = np.linalg.inv(P)

print(f"\nBasis B = {{(1,1), (1,-1)}}")
print(f"\nP (basis vectors as columns):")
print(f"  {P}")
print(f"\nP⁻¹ (standard → B):")
print(f"  {P_inv}")

# Convert several vectors
test_vectors = [(3, 1), (4, 2), (0, 6), (-1, 3)]
print(f"\n--- Converting Standard → B ---")
for v_tuple in test_vectors:
    v = np.array(v_tuple, dtype=float)
    coords_B = P_inv @ v
    # Verify by converting back
    v_back = P @ coords_B
    print(f"  {v} → [{coords_B[0]:.1f}, {coords_B[1]:.1f}]_B"
          f"  (back: {v_back})")

# Demonstrate: P converts B-coords to standard
print(f"\n--- Converting B → Standard ---")
b_coords = np.array([2.0, 3.0])
std_coords = P @ b_coords
print(f"  [2, 3]_B → standard: {std_coords}")
print(f"  Means: 2·(1,1) + 3·(1,-1) = {2*b1 + 3*b2}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: Orthonormal Bases — The Easy Case                              ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 5: Orthonormal Bases")
print("=" * 60)

# Build an orthonormal basis
q1 = np.array([3.0, 4.0]) / 5  # (3/5, 4/5)
q2 = np.array([-4.0, 3.0]) / 5  # (-4/5, 3/5)

print(f"\nOrthonormal basis:")
print(f"  q1 = {q1}")
print(f"  q2 = {q2}")
print(f"\nVerify orthonormality:")
print(f"  q1 · q2 = {np.dot(q1, q2):.10f}  (≈ 0 ✓)")
print(f"  ||q1|| = {np.linalg.norm(q1):.10f}  (= 1 ✓)")
print(f"  ||q2|| = {np.linalg.norm(q2):.10f}  (= 1 ✓)")

# Finding coordinates: just dot products!
v = np.array([7.0, 1.0])
c1_dot = np.dot(v, q1)
c2_dot = np.dot(v, q2)

# Compare with the matrix method
Q = np.column_stack([q1, q2])
Q_inv = np.linalg.inv(Q)
c_matrix = Q_inv @ v

print(f"\nv = {v}")
print(f"\n--- Dot product method (fast!) ---")
print(f"  c1 = v · q1 = {c1_dot:.4f}")
print(f"  c2 = v · q2 = {c2_dot:.4f}")
print(f"\n--- Matrix method (same answer) ---")
print(f"  P⁻¹ v = {c_matrix}")

# The magic: for orthonormal bases, P⁻¹ = Pᵀ
print(f"\n--- The magic of orthonormal bases ---")
print(f"  P⁻¹ =\n  {Q_inv}")
print(f"  Pᵀ  =\n  {Q.T}")
print(f"  P⁻¹ = Pᵀ ? {np.allclose(Q_inv, Q.T)} ✓")
print(f"\n  → No need to compute the inverse! Just transpose!")

# ✏️ EXERCISE 2:
# Create the 45° rotation orthonormal basis:
#   q1 = (cos45°, sin45°) = (1/√2, 1/√2)
#   q2 = (-sin45°, cos45°) = (-1/√2, 1/√2)
# Find the coordinates of v = (4, 0) using dot products.
# Expected: c1 = 4/√2 ≈ 2.828, c2 = -4/√2 ≈ -2.828 (wait, let me check)
# Actually: c1 = v·q1 = 4/√2 ≈ 2.828, c2 = v·q2 = -4/√2 ≈ -2.828
print("\n--- Exercise 2 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: Between Two Non-Standard Bases                                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 6: Converting Between Two Non-Standard Bases")
print("=" * 60)

# Basis A
a1 = np.array([1.0, 1.0])
a2 = np.array([0.0, 1.0])
PA = np.column_stack([a1, a2])

# Basis B
b1 = np.array([1.0, 0.0])
b2 = np.array([1.0, 1.0])
PB = np.column_stack([b1, b2])

# Vector in A-coordinates
v_A = np.array([3.0, 2.0])

# Step 1: A → Standard
v_std = PA @ v_A
print(f"\nBasis A = {{(1,1), (0,1)}}")
print(f"Basis B = {{(1,0), (1,1)}}")
print(f"\n[v]_A = {v_A}")
print(f"\nStep 1: A → Standard: v = P_A @ [v]_A = {v_std}")

# Step 2: Standard → B
v_B = np.linalg.inv(PB) @ v_std
print(f"Step 2: Standard → B: [v]_B = P_B⁻¹ @ v = {v_B}")

# Combined: transition matrix
T_A_to_B = np.linalg.inv(PB) @ PA
print(f"\nTransition matrix A → B:")
print(f"  T = P_B⁻¹ P_A =\n  {T_A_to_B}")
print(f"\nDirect: T @ [v]_A = {T_A_to_B @ v_A}  (same as {v_B})")

# Verify
v_back = PB @ v_B
print(f"\nVerify: P_B @ [v]_B = {v_back}  (= v in standard coords)")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: PCA as Change of Basis — Live Demo                             ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 7: PCA as Change of Basis")
print("=" * 60)

print("""
PCA finds the orthonormal basis where:
  • PC1 = direction of maximum variance
  • PC2 = direction of second most variance (perpendicular to PC1)
  • etc.

This is literally a change of basis from features to principal components.
""")

# Generate correlated 2D data
np.random.seed(42)
n = 200
# Data along a diagonal with noise
t = np.random.randn(n)
x = 2 * t + np.random.randn(n) * 0.5
y = 1.5 * t + np.random.randn(n) * 0.5
data = np.column_stack([x, y])

# Center the data
mean = data.mean(axis=0)
centered = data - mean

# Compute covariance and eigenvectors
cov = np.cov(centered.T)
eigenvalues, eigenvectors = np.linalg.eigh(cov)

# Sort by descending eigenvalue
idx = np.argsort(eigenvalues)[::-1]
eigenvalues = eigenvalues[idx]
eigenvectors = eigenvectors[:, idx]

pc1 = eigenvectors[:, 0]  # first principal component
pc2 = eigenvectors[:, 1]  # second principal component

print(f"  Data shape: {data.shape}")
print(f"  Mean: {mean}")
print(f"  Covariance matrix:\n  {cov}")
print(f"\n  Eigenvalues: {eigenvalues}")
print(f"  PC1 direction: {pc1}  (max variance)")
print(f"  PC2 direction: {pc2}  (min variance)")
print(f"  PC1 · PC2 = {np.dot(pc1, pc2):.10f}  (orthogonal ✓)")
print(f"\n  Variance explained:")
total_var = sum(eigenvalues)
for i, ev in enumerate(eigenvalues):
    pct = ev / total_var * 100
    bar = "█" * int(pct / 2)
    print(f"    PC{i+1}: {pct:5.1f}%  {bar}")

# Change of basis: project data onto PCs
P_pca = eigenvectors  # columns are PCs
data_pca = centered @ P_pca  # new coordinates

# --- Visualization ---
fig, axes = plt.subplots(1, 3, figsize=(17, 5.5))

# Left: original data with PC directions
ax = axes[0]
ax.scatter(centered[:, 0], centered[:, 1], c=CYAN, s=8, alpha=0.4)
scale = 3
ax.annotate('', xy=mean + pc1*scale - mean, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=ORANGE, lw=3))
ax.annotate('', xy=mean + pc2*scale - mean, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=GREEN, lw=3))
ax.text(pc1[0]*scale+0.3, pc1[1]*scale+0.3, 'PC1', color=ORANGE, fontsize=13, fontweight='bold')
ax.text(pc2[0]*scale+0.3, pc2[1]*scale+0.3, 'PC2', color=GREEN, fontsize=13, fontweight='bold')
ax.set_title("Original Basis (x, y)", fontsize=12, fontweight='bold')
ax.set_aspect('equal')
ax.grid(True, linewidth=0.3)
ax.set_xlim(-6, 6); ax.set_ylim(-6, 6)

# Middle: data in PCA coordinates
ax = axes[1]
ax.scatter(data_pca[:, 0], data_pca[:, 1], c=CYAN, s=8, alpha=0.4)
ax.axhline(0, color=GREEN, linewidth=1, alpha=0.3)
ax.axvline(0, color=ORANGE, linewidth=1, alpha=0.3)
ax.set_title("PCA Basis (PC1, PC2)", fontsize=12, fontweight='bold')
ax.set_xlabel('PC1 (max variance)', fontsize=10, color=ORANGE)
ax.set_ylabel('PC2 (min variance)', fontsize=10, color=GREEN)
ax.set_aspect('equal')
ax.grid(True, linewidth=0.3)
ax.set_xlim(-6, 6); ax.set_ylim(-6, 6)

# Right: variance comparison
ax = axes[2]
pct = eigenvalues / total_var * 100
bars = ax.bar(['PC1', 'PC2'], pct, color=[ORANGE, GREEN], alpha=0.7, edgecolor=[ORANGE, GREEN])
ax.set_ylabel('Variance Explained (%)', fontsize=11)
ax.set_title('Variance per Component', fontsize=12, fontweight='bold')
ax.set_ylim(0, 100)
for bar, p in zip(bars, pct):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
            f'{p:.1f}%', ha='center', fontsize=13, fontweight='bold', color='white')

plt.suptitle("PCA = Change of Basis to Principal Components",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig2_pca_change_of_basis.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_pca_change_of_basis.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: Graphics — World to Camera Coordinates                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 8: Graphics — Coordinate System Transforms")
print("=" * 60)

print("""
In 3D graphics, objects exist in "world coordinates" but the camera
sees them in "camera coordinates." This is a change of basis.

Camera at position (5, 3), looking left (facing -x direction).
Camera's local axes:
  right = (0, 1)    (camera's x-axis = world's y-axis)
  up    = (1, 0)    (camera's y-axis = world's x-axis, swapped!)
""")

# Camera setup (simplified 2D)
cam_pos = np.array([5.0, 3.0])
cam_right = np.array([0.0, 1.0])   # camera x = world y
cam_up = np.array([1.0, 0.0])      # camera y = world x (flipped for looking left)

P_cam = np.column_stack([cam_right, cam_up])
P_cam_inv = np.linalg.inv(P_cam)

# World objects
objects = {
    "Tree":   np.array([2.0, 5.0]),
    "Rock":   np.array([7.0, 1.0]),
    "Player": np.array([5.0, 3.0]),
}

print(f"  Camera at: {cam_pos}")
print(f"  Camera right: {cam_right}, Camera up: {cam_up}")
print(f"\n  {'Object':<10} {'World coords':>15} {'Camera coords':>15}")
print(f"  {'─'*10} {'─'*15} {'─'*15}")

for name, world_pos in objects.items():
    # Translate to camera-relative, then change basis
    relative = world_pos - cam_pos
    cam_coords = P_cam_inv @ relative
    print(f"  {name:<10} {str(world_pos):>15} {str(np.round(cam_coords, 1)):>15}")

print("""
In camera coordinates:
  • Tree is at (2, -3) — to the right and behind
  • Rock is at (-2, 2) — to the left and in front
  • Player is at (0, 0) — the camera is on the player!
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 9: Dimension of Subspaces                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 9: Dimension of Subspaces")
print("=" * 60)

subspaces = [
    ("Span of (1,0,0), (0,1,0)", [(1,0,0), (0,1,0)]),
    ("Span of (1,2,3), (2,4,6)", [(1,2,3), (2,4,6)]),
    ("Span of (1,0,1), (0,1,1), (1,1,0)", [(1,0,1), (0,1,1), (1,1,0)]),
    ("Span of (1,1,1,1)", [(1,1,1,1)]),
    ("Span of 3 vecs in R⁵", [(1,0,0,0,0), (0,1,0,0,0), (0,0,1,0,0)]),
]

print()
for name, vecs in subspaces:
    M = np.column_stack([np.array(v) for v in vecs])
    dim = np.linalg.matrix_rank(M)
    ambient = len(vecs[0])
    print(f"  {name:45s}  dim = {dim}  (in R^{ambient})")

print("""
Key insight: the dimension of a subspace ≤ ambient dimension.
  • A plane in R³ has dim 2 (needs 2 basis vectors)
  • A line in R⁵ has dim 1 (needs 1 basis vector)
  • The dimension tells you the intrinsic complexity of the subspace.
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 10: Comprehensive Visualization — Basis Grid Comparison            ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 10: Basis Grid Visualization")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(17, 5.5))

basis_configs = [
    {"name": "Standard Basis\n{e₁, e₂}", "b1": [1, 0], "b2": [0, 1], "c1": CYAN, "c2": ORANGE},
    {"name": "45° Rotation\n{q₁, q₂}", "b1": [0.707, 0.707], "b2": [-0.707, 0.707], "c1": GREEN, "c2": PURPLE},
    {"name": "Skewed Basis\n{b₁, b₂}", "b1": [1, 0.5], "b2": [0.3, 1], "c1": GOLD, "c2": PINK},
]

for ax, cfg in zip(axes, basis_configs):
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.set_aspect('equal')

    b1 = np.array(cfg["b1"])
    b2 = np.array(cfg["b2"])

    # Draw grid lines in this basis
    for i in range(-5, 6):
        # Lines of constant coordinate 1
        start = i * b1 - 5 * b2
        end = i * b1 + 5 * b2
        ax.plot([start[0], end[0]], [start[1], end[1]],
                color=cfg["c1"], alpha=0.15, linewidth=0.8)
        # Lines of constant coordinate 2
        start = i * b2 - 5 * b1
        end = i * b2 + 5 * b1
        ax.plot([start[0], end[0]], [start[1], end[1]],
                color=cfg["c2"], alpha=0.15, linewidth=0.8)

    # Draw basis vectors
    ax.annotate('', xy=b1, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=cfg["c1"], lw=2.5))
    ax.annotate('', xy=b2, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=cfg["c2"], lw=2.5))

    # Mark a vector and show its coordinates
    v = np.array([2.0, 1.5])
    coords = np.linalg.solve(np.column_stack([b1, b2]), v)
    ax.plot(*v, 'o', color='white', markersize=10, zorder=5)
    ax.text(v[0]+0.15, v[1]+0.25, f'({coords[0]:.1f}, {coords[1]:.1f})',
            color='white', fontsize=11, fontweight='bold')

    ax.set_title(cfg["name"], fontsize=12, fontweight='bold')

plt.suptitle("Same Point, Different Coordinate Grids → Different Numbers",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig3_basis_grids.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig3_basis_grids.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS EXERCISES                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 3: Build Your Own Orthonormal Basis
  Start with v1 = (3, 4).
  1. Normalize v1 to get q1.
  2. Find a vector perpendicular to q1 (hint: if q1 = (a,b), then q2 = (-b,a))
  3. Normalize q2.
  4. Verify orthonormality: q1·q2 = 0, ||q1|| = ||q2|| = 1.
  5. Find coordinates of (7, 1) using dot products.

✏️ EXERCISE 4: PCA by Hand
  Data points (already centered): (-2, -1), (-1, 0), (0, 0), (1, 0), (2, 1)
  1. Compute the 2×2 covariance matrix.
  2. Find eigenvalues and eigenvectors (use np.linalg.eigh).
  3. What percentage of variance is captured by PC1?
  4. Project the data onto PC1 only (1D representation).

✏️ EXERCISE 5: Transition Matrix
  Basis A = {(1,2), (3,1)}, Basis B = {(2,1), (1,3)}.
  Compute the transition matrix from A to B: T = P_B⁻¹ P_A.
  Use it to convert [v]_A = (1, 1) to B-coordinates.
""")

print("\n" + "=" * 60)
print("  Lab complete! Basis and change of basis are the conceptual")
print("  heart of linear algebra. Everything builds on this.")
print("=" * 60)
