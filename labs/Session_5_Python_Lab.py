"""
=============================================================================
 Session 5 — Python Lab: Linear Combinations, Span, and Independence
 Mathematics Foundations for Computer Science & AI
 Week 2, Session 5
=============================================================================

 Instructions:
 1. Run each section.
 2. Complete the exercises marked with ✏️.
 3. Focus on building geometric intuition — watch how span changes
    when you add independent vs dependent vectors.

 Requirements:
   pip install numpy matplotlib
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

plt.rcParams.update({
    'figure.facecolor': '#0f1117', 'axes.facecolor': '#0f1117',
    'axes.edgecolor': '#333', 'axes.labelcolor': '#e0e0e0',
    'text.color': '#e0e0e0', 'xtick.color': '#888', 'ytick.color': '#888',
    'grid.color': '#222', 'grid.alpha': 0.5, 'font.size': 11,
})

CYAN = '#00d4ff'; ORANGE = '#ff6b35'; GREEN = '#00e676'
PINK = '#ff4081'; GOLD = '#ffd740'; PURPLE = '#b388ff'


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 1: Linear Combinations                                            ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Linear Combinations")
print("=" * 60)

v1 = np.array([1, 2])
v2 = np.array([3, 1])

# A linear combination with specific coefficients
c1, c2 = 2, -1
result = c1 * v1 + c2 * v2
print(f"\nv1 = {v1}, v2 = {v2}")
print(f"{c1}·v1 + ({c2})·v2 = {c1}·{v1} + ({c2})·{v2} = {result}")

# Can we reach (5, 7)?
# Solve: c1*v1 + c2*v2 = target
target = np.array([5, 7])
# System: [[1, 3], [2, 1]] @ [c1, c2] = [5, 7]
A = np.column_stack([v1, v2])
coeffs = np.linalg.solve(A, target)
print(f"\nCan we reach {target}?")
print(f"  Coefficients: c1 = {coeffs[0]:.2f}, c2 = {coeffs[1]:.2f}")
print(f"  Verify: {coeffs[0]:.2f}·{v1} + {coeffs[1]:.2f}·{v2} = {coeffs[0]*v1 + coeffs[1]*v2}")

# Let's try many targets
print(f"\nReaching various targets with v1={v1}, v2={v2}:")
for t in [(1, 0), (0, 1), (3, 3), (-1, 5), (10, 10)]:
    t = np.array(t)
    c = np.linalg.solve(A, t)
    print(f"  {t} = {c[0]:.2f}·v1 + {c[1]:.2f}·v2")

# ✏️ EXERCISE 1:
# Express (7, 4) as a linear combination of v1=(1,2) and v2=(3,1).
# Expected: c1=1, c2=2
print("\n--- Exercise 1 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Visualizing Span in 2D                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Visualizing Span in 2D")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(17, 5.5))

scenarios = [
    {
        "title": "Span of 1 vector\n(a line)",
        "vectors": [np.array([2, 1])],
        "colors": [CYAN],
    },
    {
        "title": "Span of 2 independent vectors\n(the entire plane)",
        "vectors": [np.array([2, 1]), np.array([-1, 2])],
        "colors": [CYAN, ORANGE],
    },
    {
        "title": "Span of 2 parallel vectors\n(still just a line)",
        "vectors": [np.array([2, 1]), np.array([4, 2])],
        "colors": [CYAN, PINK],
    },
]

for ax, s in zip(axes, scenarios):
    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    vecs = s["vectors"]
    colors = s["colors"]

    # Show span by plotting many random linear combinations
    np.random.seed(42)
    n_samples = 500
    for _ in range(n_samples):
        coeffs = np.random.uniform(-2.5, 2.5, len(vecs))
        point = sum(c * v for c, v in zip(coeffs, vecs))
        if abs(point[0]) < 6 and abs(point[1]) < 6:
            ax.plot(point[0], point[1], '.', color=GOLD, alpha=0.15, markersize=4)

    # Draw the actual vectors
    for v, c in zip(vecs, colors):
        ax.annotate('', xy=v, xytext=(0, 0),
                    arrowprops=dict(arrowstyle='->', color=c, lw=2.5))
        ax.text(v[0] + 0.2, v[1] + 0.2, f'({v[0]},{v[1]})',
                color=c, fontsize=10, fontweight='bold')

    ax.set_title(s["title"], fontsize=12, fontweight='bold')

plt.suptitle("Span = All Points Reachable by Linear Combinations (gold dots)",
             fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig1_span_2d.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_span_2d.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Span in 3D                                                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 3: Span in 3D")
print("=" * 60)

fig = plt.figure(figsize=(16, 5.5))

configs_3d = [
    {
        "title": "Span of 1 vector\n(line in 3D)",
        "vectors": [np.array([1, 2, 1])],
        "colors": [CYAN],
    },
    {
        "title": "Span of 2 independent vectors\n(plane in 3D)",
        "vectors": [np.array([1, 0, 1]), np.array([0, 1, 1])],
        "colors": [CYAN, ORANGE],
    },
    {
        "title": "Span of 3 independent vectors\n(all of R³)",
        "vectors": [np.array([1, 0, 0]), np.array([0, 1, 0]), np.array([0, 0, 1])],
        "colors": [CYAN, ORANGE, GREEN],
    },
]

for idx, cfg in enumerate(configs_3d):
    ax = fig.add_subplot(1, 3, idx + 1, projection='3d')
    ax.set_facecolor('#0a0a14')
    vecs = cfg["vectors"]

    # Sample span
    np.random.seed(42)
    n = 800
    for _ in range(n):
        coeffs = np.random.uniform(-2, 2, len(vecs))
        point = sum(c * v for c, v in zip(coeffs, vecs))
        ax.scatter(*point, c=GOLD, alpha=0.05, s=5)

    # Draw vectors
    origin = np.zeros(3)
    for v, c in zip(vecs, cfg["colors"]):
        ax.quiver(*origin, *v, color=c, linewidth=2.5, arrow_length_ratio=0.12)

    ax.set_xlim([-3, 3]); ax.set_ylim([-3, 3]); ax.set_zlim([-3, 3])
    ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
    ax.set_title(cfg["title"], fontsize=11, fontweight='bold', pad=15)

plt.suptitle("Span Grows with Each Independent Vector",
             fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig2_span_3d.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_span_3d.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: Testing Linear Independence                                    ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 4: Testing Linear Independence")
print("=" * 60)

def are_independent(vectors):
    """Test if a list of vectors is linearly independent.

    Method: form a matrix with vectors as columns.
    If rank == number of vectors, they're independent.
    """
    M = np.column_stack(vectors)
    rank = np.linalg.matrix_rank(M)
    n_vectors = len(vectors)
    independent = (rank == n_vectors)
    return independent, rank

# Test cases
test_sets = [
    ("Standard basis (2D)", [(1,0), (0,1)]),
    ("Non-parallel (2D)", [(1,2), (3,1)]),
    ("Parallel (2D)", [(1,2), (2,4)]),
    ("Standard basis (3D)", [(1,0,0), (0,1,0), (0,0,1)]),
    ("Dependent trio (3D)", [(1,2,3), (4,5,6), (7,8,9)]),
    ("Independent trio (3D)", [(1,0,1), (0,1,1), (1,1,0)]),
    ("4 vectors in R³", [(1,0,0), (0,1,0), (0,0,1), (1,1,1)]),
]

print()
for name, vecs in test_sets:
    vecs_np = [np.array(v) for v in vecs]
    indep, rank = are_independent(vecs_np)
    status = "✓ Independent" if indep else "✗ Dependent"
    print(f"  {name:30s}  {len(vecs)} vectors  rank={rank}  {status}")

# Determinant method (square case)
print(f"\n--- Determinant Method (for n vectors in Rⁿ) ---")

M1 = np.array([[1, 3], [2, 1]])
print(f"\n  Matrix: [[1, 3], [2, 1]]")
print(f"  det = {np.linalg.det(M1):.1f} ≠ 0 → Independent ✓")

M2 = np.array([[1, 2], [2, 4]])
print(f"\n  Matrix: [[1, 2], [2, 4]]")
print(f"  det = {np.linalg.det(M2):.1f} = 0 → Dependent ✗")

M3 = np.array([[1, 4, 7], [2, 5, 8], [3, 6, 9]])
print(f"\n  Matrix: [[1,4,7], [2,5,8], [3,6,9]]")
print(f"  det = {np.linalg.det(M3):.1f} = 0 → Dependent ✗")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: Visualizing Independence vs Dependence                          ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 5: Visualizing Independence vs Dependence")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(17, 5.5))

cases = [
    {
        "title": "2 Independent Vectors\n→ Span = entire R²",
        "vecs": [np.array([2, 1]), np.array([-1, 2])],
        "colors": [CYAN, ORANGE],
        "indep": True,
    },
    {
        "title": "2 Dependent Vectors\n→ Span = line only",
        "vecs": [np.array([2, 1]), np.array([-4, -2])],
        "colors": [CYAN, PINK],
        "indep": False,
    },
    {
        "title": "3 Vectors in R² (always dependent)\n→ Still just R²",
        "vecs": [np.array([2, 1]), np.array([-1, 2]), np.array([1, 3])],
        "colors": [CYAN, ORANGE, GREEN],
        "indep": False,
    },
]

for ax, case in zip(axes, cases):
    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    for v, c in zip(case["vecs"], case["colors"]):
        ax.annotate('', xy=v, xytext=(0, 0),
                    arrowprops=dict(arrowstyle='->', color=c, lw=2.5))
        ax.text(v[0]+0.2, v[1]+0.2, f'({v[0]},{v[1]})',
                color=c, fontsize=10, fontweight='bold')

    # Check if third is a combo of first two (for 3-vector case)
    if len(case["vecs"]) >= 2 and not case["indep"] and len(case["vecs"]) == 2:
        # Show they're on the same line
        v = case["vecs"][0]
        for t in np.linspace(-3, 3, 100):
            pt = t * v
            if abs(pt[0]) < 6 and abs(pt[1]) < 6:
                ax.plot(pt[0], pt[1], '.', color=GOLD, alpha=0.2, markersize=3)

    badge_color = GREEN if case["indep"] else PINK
    badge_text = "INDEPENDENT" if case["indep"] else "DEPENDENT"
    ax.text(0.5, 0.02, badge_text, transform=ax.transAxes,
            ha='center', fontsize=12, fontweight='bold', color=badge_color)
    ax.set_title(case["title"], fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig("fig3_independence.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig3_independence.png")

# ✏️ EXERCISE 2:
# Check if these vectors are linearly independent:
# v1 = (1, 0, 2, 1), v2 = (0, 1, 1, 3), v3 = (2, 1, 5, 5)
# Hint: use are_independent() or check if v3 = c1*v1 + c2*v2
print("\n--- Exercise 2 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: Application — RGB Color Mixing                                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 6: Application — RGB Color Mixing")
print("=" * 60)

print("""
Every color on your screen is a LINEAR COMBINATION:
  Color = r·Red + g·Green + b·Blue

The RGB basis vectors are linearly independent in "color space."
Let's visualize this.
""")

fig, axes = plt.subplots(2, 5, figsize=(16, 6.5))

# Top row: basis colors and simple combinations
combos_top = [
    ("Red\n(255, 0, 0)", (255, 0, 0)),
    ("Green\n(0, 255, 0)", (0, 255, 0)),
    ("Blue\n(0, 0, 255)", (0, 0, 255)),
    ("R + G = Yellow\n(255, 255, 0)", (255, 255, 0)),
    ("R + B = Magenta\n(255, 0, 255)", (255, 0, 255)),
]

# Bottom row: more combinations
combos_bot = [
    ("G + B = Cyan\n(0, 255, 255)", (0, 255, 255)),
    ("R + G + B = White\n(255, 255, 255)", (255, 255, 255)),
    ("0.5R + 0.5G\n(128, 128, 0)", (128, 128, 0)),
    ("0.3R + 0.2G + 0.9B\n(77, 51, 230)", (77, 51, 230)),
    ("Dark Gray\n(64, 64, 64)", (64, 64, 64)),
]

for ax, (label, rgb) in zip(axes[0], combos_top):
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    color = tuple(c/255 for c in rgb)
    ax.add_patch(plt.Rectangle((0.1, 0.1), 0.8, 0.8, facecolor=color,
                               edgecolor='white', linewidth=1.5, transform=ax.transAxes))
    ax.set_title(label, fontsize=9, fontweight='bold')
    ax.axis('off')

for ax, (label, rgb) in zip(axes[1], combos_bot):
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    color = tuple(c/255 for c in rgb)
    ax.add_patch(plt.Rectangle((0.1, 0.1), 0.8, 0.8, facecolor=color,
                               edgecolor='white', linewidth=1.5, transform=ax.transAxes))
    ax.set_title(label, fontsize=9, fontweight='bold')
    ax.axis('off')

plt.suptitle("RGB Colors as Linear Combinations of 3 Independent Basis Vectors",
             fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig4_rgb_colors.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig4_rgb_colors.png")

# Mathematical representation
R = np.array([255, 0, 0])
G = np.array([0, 255, 0])
B = np.array([0, 0, 255])

print(f"  R, G, B are independent: {are_independent([R, G, B])[0]}")
print(f"  They span all of R³ (16.7 million colors)")

yellow = 1.0 * R + 1.0 * G + 0.0 * B
print(f"\n  Yellow = 1.0·R + 1.0·G + 0.0·B = {yellow}")
print(f"  Any color = c₁·R + c₂·G + c₃·B where 0 ≤ c ≤ 1")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: Application — Feature Redundancy Detection                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 7: Application — Feature Redundancy Detection")
print("=" * 60)

print("""
In ML, each feature is a column vector. Dependent features = wasted dimensions.
Let's detect redundancy in a dataset.
""")

# Simulated dataset: 5 features, 100 data points
np.random.seed(42)
n_samples = 100

# Independent features
height_cm = np.random.normal(170, 10, n_samples)
weight_kg = np.random.normal(70, 15, n_samples)
age = np.random.normal(35, 12, n_samples)

# Dependent features (derived from independent ones)
height_in = height_cm / 2.54                    # exact linear dependence
bmi = weight_kg / (height_cm / 100)**2          # nonlinear (not detected by linear independence)
height_plus_noise = height_cm + np.random.normal(0, 0.01, n_samples)  # nearly dependent

features = np.column_stack([height_cm, weight_kg, age, height_in, height_plus_noise])
feature_names = ["height_cm", "weight_kg", "age", "height_in", "height+noise"]

print(f"  Features: {feature_names}")
print(f"  Shape: {features.shape} ({n_samples} samples × {len(feature_names)} features)")

# Check rank
rank = np.linalg.matrix_rank(features)
print(f"\n  Matrix rank: {rank}")
print(f"  Number of features: {len(feature_names)}")
print(f"  Redundant features: {len(feature_names) - rank}")

# Pairwise correlation to find the culprit
print(f"\n  --- Pairwise Absolute Correlations ---")
corr = np.corrcoef(features.T)
for i in range(len(feature_names)):
    for j in range(i+1, len(feature_names)):
        c = abs(corr[i, j])
        flag = " ← DEPENDENT!" if c > 0.999 else ""
        if c > 0.8:
            print(f"    {feature_names[i]:15s} vs {feature_names[j]:15s}: {c:.6f}{flag}")

print("""
Result: height_cm and height_in are perfectly correlated (one is a
linear function of the other). height+noise is nearly dependent.
In practice: drop height_in before training your model.
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: Application — Data Dimensionality                              ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 8: Application — Data Lives in a Lower-Dimensional Subspace")
print("=" * 60)

print("""
100-dimensional data might actually live on a 3D surface.
This means the data can be described by just 3 independent directions.
Let's demonstrate.
""")

np.random.seed(42)

# True structure: 3 independent directions in R^20
n_samples = 200
n_dims = 20

# Three "true" directions
d1 = np.random.randn(n_dims); d1 /= np.linalg.norm(d1)
d2 = np.random.randn(n_dims); d2 /= np.linalg.norm(d2)
d3 = np.random.randn(n_dims); d3 /= np.linalg.norm(d3)

# Data is a linear combination of these 3 directions + tiny noise
coeffs = np.random.randn(n_samples, 3)
data = coeffs[:, 0:1] * d1 + coeffs[:, 1:2] * d2 + coeffs[:, 2:3] * d3
data += np.random.randn(n_samples, n_dims) * 0.01  # tiny noise

print(f"  Data shape: {data.shape} ({n_samples} samples × {n_dims} dimensions)")
print(f"  Apparent dimensionality: {n_dims}")

# Compute rank
rank = np.linalg.matrix_rank(data, tol=0.1)
print(f"  True rank (with tolerance): {rank}")

# SVD to see the singular values
U, S, Vt = np.linalg.svd(data, full_matrices=False)
print(f"\n  Top 8 singular values:")
for i in range(8):
    bar = "█" * int(S[i] / S[0] * 30)
    print(f"    σ_{i+1} = {S[i]:8.3f}  {bar}")

print(f"""
  The first 3 singular values are large, the rest are near zero.
  → The data has intrinsic dimension 3, even though it lives in R^{n_dims}.
  → We can compress 20 features down to 3 with almost no information loss.
  → This is the idea behind PCA (Session 14).
""")

# Visualization: singular value decay
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(range(1, len(S)+1), S, color=CYAN, alpha=0.7, edgecolor=CYAN)
ax.axhline(0.1, color=PINK, linewidth=1.5, linestyle='--', label='Noise floor')
ax.set_xlabel('Component index', fontsize=12)
ax.set_ylabel('Singular value', fontsize=12)
ax.set_title('Singular Values Reveal True Dimensionality\n(3 real dimensions in 20D data)',
             fontsize=13, fontweight='bold')
ax.legend(facecolor='#1a1a2e', edgecolor='#333', labelcolor='#e0e0e0')
ax.set_xticks(range(1, len(S)+1))

# Annotate
ax.annotate('3 real dimensions', xy=(2, S[1]), xytext=(6, S[0]*0.8),
            arrowprops=dict(arrowstyle='->', color=GOLD, lw=1.5),
            fontsize=11, color=GOLD, fontweight='bold')
ax.annotate('noise', xy=(6, S[5]), xytext=(10, S[0]*0.3),
            arrowprops=dict(arrowstyle='->', color=PINK, lw=1.5),
            fontsize=11, color=PINK)

plt.tight_layout()
plt.savefig("fig5_singular_values.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig5_singular_values.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 9: Building Intuition — Adding Vectors to a Set                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 9: Building Intuition — Does a New Vector Expand the Span?")
print("=" * 60)

def check_expansion(existing_vectors, new_vector):
    """Check if adding new_vector expands the span of existing_vectors."""
    if len(existing_vectors) == 0:
        return True, 1  # any nonzero vector expands from nothing

    M_before = np.column_stack(existing_vectors)
    rank_before = np.linalg.matrix_rank(M_before)

    M_after = np.column_stack(existing_vectors + [new_vector])
    rank_after = np.linalg.matrix_rank(M_after)

    expands = rank_after > rank_before
    return expands, rank_after

# Start with nothing, keep adding vectors
vectors_to_add = [
    np.array([1, 0, 0]),
    np.array([0, 1, 0]),
    np.array([2, 3, 0]),    # dependent on first two!
    np.array([0, 0, 1]),
    np.array([1, 1, 1]),    # dependent on all three!
]

labels = ["(1,0,0)", "(0,1,0)", "(2,3,0)", "(0,0,1)", "(1,1,1)"]

current = []
print()
for v, label in zip(vectors_to_add, labels):
    expands, new_rank = check_expansion(current, v)
    status = f"✓ EXPANDS span (rank → {new_rank})" if expands else f"✗ Redundant (rank stays {new_rank})"
    print(f"  Add {label:10s}  →  {status}")
    current.append(v)

print("""
Key observations:
  • (2,3,0) didn't expand the span because 2·(1,0,0) + 3·(0,1,0) = (2,3,0)
  • (0,0,1) expanded from rank 2 to rank 3 — a genuinely new direction
  • (1,1,1) is redundant because (1,0,0) + (0,1,0) + (0,0,1) = (1,1,1)
  • Once you reach rank 3 in R³, no vector can expand the span further
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS EXERCISES                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 3: Neural Network Layer Analysis
  A neural network layer has 4 neurons with weight vectors:
    w1 = (1, 0, 0)
    w2 = (0, 1, 0)
    w3 = (1, 1, 0)     ← is this independent of w1, w2?
    w4 = (0, 0, 1)

  Questions:
  1. What is the rank of the weight matrix [w1|w2|w3|w4]?
  2. Which neuron is redundant?
  3. What would happen if you removed the redundant neuron?

  Use are_independent() and check_expansion() to answer.
""")
# YOUR CODE HERE

print("""
✏️ EXERCISE 4: Color Challenge
  Can you create the color (100, 200, 50) using these basis vectors?
    B1 = (255, 0, 0)
    B2 = (0, 255, 0)

  What about with all three RGB basis vectors?
  Hint: solve for coefficients using np.linalg.lstsq or np.linalg.solve.
""")
# YOUR CODE HERE

print("""
✏️ EXERCISE 5: Is the Data Redundant?
  A dataset has features:
    f1 = [1, 2, 3, 4, 5]
    f2 = [2, 4, 6, 8, 10]
    f3 = [1, 3, 5, 7, 9]

  1. Are f1 and f2 independent? (check ratios)
  2. What is the rank of [f1|f2|f3]?
  3. Which feature(s) should you drop?
""")
# YOUR CODE HERE


print("\n" + "=" * 60)
print("  Lab complete! You now understand linear combinations,")
print("  span, and independence — the core of linear algebra.")
print("=" * 60)
