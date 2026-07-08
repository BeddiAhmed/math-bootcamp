"""
=============================================================================
 Session 4 — Python Lab: Vectors in Practice
 Norms, Distance Metrics, Regularization, and NumPy Fluency
 Mathematics Foundations for Computer Science & AI
 Week 1, Session 4
=============================================================================

 Instructions:
 1. Run each section one at a time.
 2. Read the comments — they connect code to the math.
 3. Complete the exercises marked with ✏️.
 4. This lab is heavier on coding than previous labs. That's intentional —
    from here on, you should be thinking in NumPy.

 Requirements:
   pip install numpy matplotlib
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import matplotlib.patches as mpatches

# ── Styling ─────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': '#0f1117',
    'axes.facecolor': '#0f1117',
    'axes.edgecolor': '#333',
    'axes.labelcolor': '#e0e0e0',
    'text.color': '#e0e0e0',
    'xtick.color': '#888',
    'ytick.color': '#888',
    'grid.color': '#222',
    'grid.alpha': 0.5,
    'font.family': 'sans-serif',
    'font.size': 11,
})

CYAN   = '#00d4ff'
ORANGE = '#ff6b35'
GREEN  = '#00e676'
PINK   = '#ff4081'
GOLD   = '#ffd740'
PURPLE = '#b388ff'
WHITE  = '#e0e0e0'


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 1: Computing Norms with NumPy                                      ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Computing Norms with NumPy")
print("=" * 60)

v = np.array([3, -4, 1])

# Manual computation
l1_manual = abs(3) + abs(-4) + abs(1)
l2_manual = np.sqrt(3**2 + (-4)**2 + 1**2)
linf_manual = max(abs(3), abs(-4), abs(1))

print(f"\nv = {v}")
print(f"\n--- Manual ---")
print(f"  L1:  |3| + |-4| + |1| = {l1_manual}")
print(f"  L2:  √(9 + 16 + 1)   = {l2_manual:.4f}")
print(f"  L∞:  max(3, 4, 1)     = {linf_manual}")

# NumPy computation
l1  = np.linalg.norm(v, ord=1)
l2  = np.linalg.norm(v, ord=2)     # default
l2d = np.linalg.norm(v)            # same as ord=2
linf = np.linalg.norm(v, ord=np.inf)

print(f"\n--- NumPy ---")
print(f"  np.linalg.norm(v, ord=1)      = {l1}")
print(f"  np.linalg.norm(v, ord=2)      = {l2:.4f}")
print(f"  np.linalg.norm(v)             = {l2d:.4f}  (default = L2)")
print(f"  np.linalg.norm(v, ord=np.inf) = {linf}")

# The Lp general formula
print(f"\n--- General Lp norms ---")
for p in [0.5, 1, 2, 3, 5, 10, 50]:
    if p == np.inf:
        val = linf
    else:
        val = np.sum(np.abs(v)**p)**(1/p)
    print(f"  L{p:<5} norm = {val:.4f}")
print(f"  L∞    norm = {linf:.4f}  (limit as p → ∞)")

# Key relationship: L∞ ≤ L2 ≤ L1
print(f"\n--- Ordering (always holds) ---")
print(f"  L∞ ({linf}) ≤ L2 ({l2:.2f}) ≤ L1 ({l1})  ✓")

# ✏️ EXERCISE 1:
# Compute L1, L2, and L∞ norms of w = (1, -2, 3, -4, 5)
# Expected: L1=15, L2=√55≈7.416, L∞=5
print("\n--- Exercise 1 ---")
w = np.array([1, -2, 3, -4, 5])
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Unit Ball Visualization                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Unit Ball Visualization")
print("=" * 60)

fig, axes = plt.subplots(1, 4, figsize=(18, 4.5))

norms_to_plot = [
    (0.5, "L0.5 (not a norm)", PINK),
    (1,   "L1 (Manhattan)", CYAN),
    (2,   "L2 (Euclidean)", ORANGE),
    (100, "L∞ (Chebyshev)", GREEN),  # p=100 ≈ ∞
]

theta = np.linspace(0, 2*np.pi, 1000)

for ax, (p, title, color) in zip(axes, norms_to_plot):
    # Points on the unit ball boundary for norm p
    # |x|^p + |y|^p = 1 → y = (1 - |x|^p)^(1/p)
    x_vals = np.linspace(-1, 1, 2000)
    y_pos = []
    y_neg = []
    x_valid = []

    for x in x_vals:
        remainder = 1 - abs(x)**p
        if remainder >= 0:
            y = remainder**(1/p)
            x_valid.append(x)
            y_pos.append(y)
            y_neg.append(-y)

    ax.fill_between(x_valid, y_neg, y_pos, alpha=0.15, color=color)
    ax.plot(x_valid, y_pos, color=color, linewidth=2)
    ax.plot(x_valid, y_neg, color=color, linewidth=2)

    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)
    ax.set_title(title, fontsize=12, fontweight='bold', color=color)

plt.suptitle("Unit Balls: All Points Where ||v||_p ≤ 1",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig1_unit_balls.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_unit_balls.png")

print("""
Key observations:
  • L1 ball is a diamond — corners on the axes (promotes sparsity)
  • L2 ball is a circle — smooth, no preferred direction
  • L∞ ball is a square — all axes treated equally up to the max
  • As p → ∞, the ball approaches a square
  • As p → 0, the ball develops spikes (not actually a norm for p < 1)
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Normalization                                                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 3: Normalization")
print("=" * 60)

v = np.array([3.0, 4.0])

# L2 normalization (unit vector)
v_l2 = v / np.linalg.norm(v, ord=2)
print(f"\nOriginal:         v = {v},  ||v||_2 = {np.linalg.norm(v)}")
print(f"L2 normalized:    v̂ = {v_l2}, ||v̂||_2 = {np.linalg.norm(v_l2):.1f}")

# L1 normalization (sums to 1)
v_l1 = v / np.linalg.norm(v, ord=1)
print(f"\nL1 normalized:    v̂ = {v_l1}, sum = {np.sum(v_l1):.1f}")

# Real-world example: word frequency vector
doc = np.array([5, 3, 0, 0, 2, 0, 1, 0])  # word counts
vocab = ["the", "cat", "dog", "bird", "sat", "ran", "on", "flew"]

print(f"\nWord counts:     {doc}")
print(f"Vocabulary:      {vocab}")

# L1 normalization → relative frequencies (probability distribution)
doc_l1 = doc / np.linalg.norm(doc, ord=1)
print(f"L1 normalized:   {np.round(doc_l1, 3)}")
print(f"Sum:             {np.sum(doc_l1):.1f} (probability distribution!)")

# L2 normalization → unit vector (for cosine similarity)
doc_l2 = doc / np.linalg.norm(doc, ord=2)
print(f"L2 normalized:   {np.round(doc_l2, 3)}")
print(f"L2 norm:         {np.linalg.norm(doc_l2):.1f}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: Distance Metrics — Comparison                                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 4: Distance Metrics — Comparison")
print("=" * 60)

a = np.array([1, 2])
b = np.array([4, 6])
diff = b - a

d_l1  = np.linalg.norm(diff, ord=1)
d_l2  = np.linalg.norm(diff, ord=2)
d_inf = np.linalg.norm(diff, ord=np.inf)

print(f"\na = {a}, b = {b}")
print(f"Difference: {diff}")
print(f"\n  Manhattan (L1):  {d_l1}")
print(f"  Euclidean (L2):  {d_l2}")
print(f"  Chebyshev (L∞):  {d_inf}")

# --- Visualization: Distance "circles" under different norms ---
fig, axes = plt.subplots(1, 3, figsize=(16, 5))

center = np.array([2, 2])
radius = 2

norms_vis = [
    (1,      "L1 (Manhattan)", CYAN),
    (2,      "L2 (Euclidean)", ORANGE),
    (np.inf, "L∞ (Chebyshev)", GREEN),
]

for ax, (p, title, color) in zip(axes, norms_vis):
    ax.set_xlim(-1, 5)
    ax.set_ylim(-1, 5)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)

    # Generate points at distance = radius under norm p
    theta = np.linspace(0, 2*np.pi, 1000)
    unit_circle = np.column_stack([np.cos(theta), np.sin(theta)])

    boundary = []
    for pt in unit_circle:
        # Scale pt so that its p-norm = radius
        pt_norm = np.linalg.norm(pt, ord=p)
        if pt_norm > 0:
            scaled = pt * (radius / pt_norm)
            boundary.append(center + scaled)

    boundary = np.array(boundary)
    ax.fill(boundary[:, 0], boundary[:, 1], alpha=0.12, color=color)
    ax.plot(boundary[:, 0], boundary[:, 1], color=color, linewidth=2)

    ax.plot(*center, 'o', color=WHITE, markersize=8)
    ax.text(center[0]+0.15, center[1]+0.15, 'center', color=WHITE, fontsize=10)

    ax.set_title(f'{title}\n"Circle" of radius {radius}', fontsize=12, fontweight='bold', color=color)

plt.suptitle('What "Distance = 2" Looks Like Under Different Norms',
             fontsize=14, fontweight='bold', y=1.04)
plt.tight_layout()
plt.savefig("fig2_distance_circles.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_distance_circles.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: Norms in Regularization — The Key ML Application               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 5: Norms in Regularization")
print("=" * 60)

print("""
Regularization adds a penalty to the loss function:

  Total Loss = Data Loss + λ × Penalty(w)

  L1 (Lasso): Penalty = ||w||₁  → drives weights to exactly 0
  L2 (Ridge): Penalty = ||w||₂² → shrinks all weights toward 0
""")

# Simulate a weight vector during training
np.random.seed(42)
w_init = np.random.randn(20) * 2  # 20 features, random initial weights

lambda_val = 0.5

# Simulate L1 vs L2 regularization effect (simplified)
# L1: subtract λ·sign(w) (soft thresholding)
# L2: multiply by (1 - λ·step) (proportional shrinkage)

steps = 50
w_l1 = w_init.copy()
w_l2 = w_init.copy()
lr = 0.1

history_l1 = [w_l1.copy()]
history_l2 = [w_l2.copy()]

for _ in range(steps):
    # L1: soft thresholding (proximal gradient step)
    w_l1 = np.sign(w_l1) * np.maximum(np.abs(w_l1) - lr * lambda_val, 0)
    # L2: proportional shrinkage
    w_l2 = w_l2 * (1 - lr * lambda_val)
    history_l1.append(w_l1.copy())
    history_l2.append(w_l2.copy())

print(f"Initial weights (20 features):")
print(f"  {np.round(w_init, 2)}")
print(f"\nAfter {steps} steps of L1 regularization:")
print(f"  {np.round(w_l1, 2)}")
print(f"  Nonzero weights: {np.sum(np.abs(w_l1) > 1e-10)} / 20")
print(f"\nAfter {steps} steps of L2 regularization:")
print(f"  {np.round(w_l2, 2)}")
print(f"  Nonzero weights: {np.sum(np.abs(w_l2) > 1e-10)} / 20")

# --- Visualization: L1 vs L2 weight evolution ---
fig, axes = plt.subplots(2, 2, figsize=(16, 10))

# Top row: final weight comparison
ax = axes[0, 0]
x = np.arange(20)
ax.bar(x - 0.2, w_init, 0.35, color='#555', alpha=0.5, label='Initial')
ax.bar(x + 0.2, w_l1, 0.35, color=CYAN, alpha=0.8, label='After L1')
ax.axhline(0, color='#444', linewidth=0.5)
ax.set_xlabel('Feature index')
ax.set_ylabel('Weight value')
ax.set_title('L1 Regularization (Lasso) — Sparse Result', fontsize=12, fontweight='bold', color=CYAN)
ax.legend(facecolor='#1a1a2e', edgecolor='#333', labelcolor=WHITE, fontsize=9)

ax = axes[0, 1]
ax.bar(x - 0.2, w_init, 0.35, color='#555', alpha=0.5, label='Initial')
ax.bar(x + 0.2, w_l2, 0.35, color=ORANGE, alpha=0.8, label='After L2')
ax.axhline(0, color='#444', linewidth=0.5)
ax.set_xlabel('Feature index')
ax.set_ylabel('Weight value')
ax.set_title('L2 Regularization (Ridge) — All Weights Shrink', fontsize=12, fontweight='bold', color=ORANGE)
ax.legend(facecolor='#1a1a2e', edgecolor='#333', labelcolor=WHITE, fontsize=9)

# Bottom row: weight evolution over time
ax = axes[1, 0]
history_l1_arr = np.array(history_l1)
for i in range(20):
    alpha = 0.8 if abs(w_init[i]) > 1.5 else 0.3
    ax.plot(history_l1_arr[:, i], color=CYAN, alpha=alpha, linewidth=1)
ax.axhline(0, color=GOLD, linewidth=1, linestyle='--', alpha=0.5)
ax.set_xlabel('Step')
ax.set_ylabel('Weight value')
ax.set_title('L1: Weights Hit Zero and Stay', fontsize=11, fontweight='bold', color=CYAN)

ax = axes[1, 1]
history_l2_arr = np.array(history_l2)
for i in range(20):
    alpha = 0.8 if abs(w_init[i]) > 1.5 else 0.3
    ax.plot(history_l2_arr[:, i], color=ORANGE, alpha=alpha, linewidth=1)
ax.axhline(0, color=GOLD, linewidth=1, linestyle='--', alpha=0.5)
ax.set_xlabel('Step')
ax.set_ylabel('Weight value')
ax.set_title('L2: Weights Decay Exponentially, Never Reach Zero', fontsize=11, fontweight='bold', color=ORANGE)

plt.suptitle("L1 vs L2 Regularization: Sparsity vs Shrinkage",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig3_regularization.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig3_regularization.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: Why L1 Produces Sparsity — Geometric Proof                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 6: Why L1 Produces Sparsity (Geometric View)")
print("=" * 60)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Loss contours (elliptical) centered at the unconstrained optimum
w1_opt, w2_opt = 0.3, 0.8
theta = np.linspace(0, 2*np.pi, 200)

for ax, (norm_p, title, color) in zip(axes, [(1, "L1 Constraint (Diamond)", CYAN), (2, "L2 Constraint (Circle)", ORANGE)]):
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.8, 1.8)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    # Constraint region
    if norm_p == 1:
        diamond = plt.Polygon([(1,0), (0,1), (-1,0), (0,-1)],
                              fill=True, facecolor=color, alpha=0.1,
                              edgecolor=color, linewidth=2)
        ax.add_patch(diamond)
    else:
        circle = plt.Circle((0, 0), 1, fill=True, facecolor=color, alpha=0.1,
                            edgecolor=color, linewidth=2)
        ax.add_patch(circle)

    # Loss contours (ellipses centered at optimum)
    for r in [0.3, 0.5, 0.7, 0.9, 1.1, 1.4]:
        ex = w1_opt + r * 0.8 * np.cos(theta)
        ey = w2_opt + r * 1.2 * np.sin(theta)
        ax.plot(ex, ey, color='#555', linewidth=0.8, alpha=0.6)

    # Unconstrained optimum
    ax.plot(w1_opt, w2_opt, '*', color=GOLD, markersize=15, zorder=5)
    ax.text(w1_opt + 0.1, w2_opt + 0.1, 'Optimum\n(unconstrained)',
            color=GOLD, fontsize=9)

    # Constrained optimum (approximate)
    if norm_p == 1:
        # L1: likely hits corner at (0, 1)
        cx, cy = 0, 1
        ax.plot(cx, cy, 'o', color=GREEN, markersize=12, zorder=5)
        ax.text(cx - 0.5, cy + 0.1, f'Constrained\noptimum\nw₁ = 0!',
                color=GREEN, fontsize=10, fontweight='bold')
    else:
        # L2: hits circle at roughly (0.35, 0.94)
        angle = np.arctan2(w2_opt, w1_opt)
        cx = np.cos(angle)
        cy = np.sin(angle)
        ax.plot(cx, cy, 'o', color=GREEN, markersize=12, zorder=5)
        ax.text(cx + 0.1, cy + 0.1, f'Constrained\noptimum\nw₁ ≈ {cx:.2f}',
                color=GREEN, fontsize=10, fontweight='bold')

    ax.set_xlabel('w₁', fontsize=12)
    ax.set_ylabel('w₂', fontsize=12)
    ax.set_title(title, fontsize=13, fontweight='bold', color=color)

plt.suptitle("Why L1 Regularization Produces Sparsity",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig4_sparsity_geometry.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig4_sparsity_geometry.png")

print("""
The loss contours (gray ellipses) expand from the unconstrained optimum ★.
The first point where a contour touches the constraint region is the
constrained optimum ●.

  • L1 diamond: contours almost always hit a CORNER first.
    Corners lie on axes → some weight = 0 → SPARSITY.

  • L2 circle: contours hit the smooth boundary.
    No corners → both weights stay nonzero → NO SPARSITY.

This is THE geometric reason L1 does feature selection.
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: NumPy Fluency — Week 1 Cheat Sheet                             ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 7: NumPy Fluency — Complete Week 1 Reference")
print("=" * 60)

print("\n--- Vector Creation ---")
v = np.array([1, 2, 3])
print(f"  np.array([1,2,3])         = {v}")
print(f"  np.zeros(3)               = {np.zeros(3)}")
print(f"  np.ones(4)                = {np.ones(4)}")
print(f"  np.arange(0, 6, 2)        = {np.arange(0, 6, 2)}")
print(f"  np.linspace(0, 1, 5)      = {np.linspace(0, 1, 5)}")
print(f"  np.random.randn(3)        = {np.round(np.random.randn(3), 3)}")

print("\n--- Arithmetic (Session 1) ---")
u = np.array([3, 4]); v = np.array([1, 2])
print(f"  u + v = {u + v}")
print(f"  u - v = {u - v}")
print(f"  3 * u = {3 * u}")

print("\n--- Norms (Session 4) ---")
w = np.array([3, -4, 1])
print(f"  L1:  np.linalg.norm(w, 1)      = {np.linalg.norm(w, 1)}")
print(f"  L2:  np.linalg.norm(w)         = {np.linalg.norm(w):.4f}")
print(f"  L∞:  np.linalg.norm(w, np.inf) = {np.linalg.norm(w, np.inf)}")

print("\n--- Dot Product (Session 2) ---")
a = np.array([1, 2, 3]); b = np.array([4, -1, 2])
print(f"  np.dot(a, b) = {np.dot(a, b)}")
print(f"  a @ b        = {a @ b}")

print("\n--- Cross Product (Session 3) ---")
print(f"  np.cross([1,0,0], [0,1,0]) = {np.cross([1,0,0], [0,1,0])}")

print("\n--- Normalization ---")
v = np.array([3.0, 4.0])
print(f"  v / ||v|| = {v / np.linalg.norm(v)}")

print("\n--- Distance ---")
a = np.array([1, 2]); b = np.array([4, 6])
print(f"  Euclidean: {np.linalg.norm(a-b)}")
print(f"  Manhattan: {np.sum(np.abs(a-b))}")
print(f"  Chebyshev: {np.max(np.abs(a-b))}")

print("\n--- Cosine Similarity ---")
u = np.array([1, 1]); v = np.array([1, 0])
cos_sim = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
print(f"  cos_sim({u}, {v}) = {cos_sim:.4f}")

print("\n--- Angle ---")
angle = np.degrees(np.arccos(np.clip(cos_sim, -1, 1)))
print(f"  angle = {angle:.1f}°")

print("\n--- Projection ---")
u = np.array([6.0, 2.0]); v = np.array([3.0, 0.0])
proj = (np.dot(u, v) / np.dot(v, v)) * v
print(f"  proj_{'{v}'}(u) = {proj}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: Curse of Dimensionality                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 8: Curse of Dimensionality")
print("=" * 60)

print("""
In high dimensions, all pairwise distances converge!
This makes nearest-neighbor methods unreliable.

Let's demonstrate by generating random points in increasing dimensions
and measuring the ratio of max distance to min distance.
""")

np.random.seed(42)
n_points = 100
dimensions = [2, 5, 10, 50, 100, 500, 1000]

print(f"  {'Dim':>6}  {'Mean L2 dist':>12}  {'Max/Min ratio':>14}  {'Mean L1 dist':>12}  {'L1 Max/Min':>11}")
print(f"  {'─'*6}  {'─'*12}  {'─'*14}  {'─'*12}  {'─'*11}")

ratios_l2 = []
ratios_l1 = []

for d in dimensions:
    points = np.random.randn(n_points, d)

    # Compute all pairwise L2 distances
    dists_l2 = []
    dists_l1 = []
    for i in range(n_points):
        for j in range(i+1, min(i+20, n_points)):  # sample pairs for speed
            dists_l2.append(np.linalg.norm(points[i] - points[j]))
            dists_l1.append(np.linalg.norm(points[i] - points[j], ord=1))

    dists_l2 = np.array(dists_l2)
    dists_l1 = np.array(dists_l1)

    ratio_l2 = np.max(dists_l2) / (np.min(dists_l2) + 1e-10)
    ratio_l1 = np.max(dists_l1) / (np.min(dists_l1) + 1e-10)
    ratios_l2.append(ratio_l2)
    ratios_l1.append(ratio_l1)

    print(f"  {d:>6}  {np.mean(dists_l2):>12.2f}  {ratio_l2:>14.2f}  {np.mean(dists_l1):>12.2f}  {ratio_l1:>11.2f}")

print("""
As dimensions increase:
  • All L2 distances grow (expected: √d scaling)
  • The max/min RATIO shrinks → distances become less distinguishable
  • L1 distances preserve contrast slightly better in high dimensions
  
This is why cosine similarity (which ignores magnitude) often outperforms
Euclidean distance for high-dimensional data like text embeddings.
""")

# Visualization
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(dimensions, ratios_l2, 'o-', color=ORANGE, linewidth=2, markersize=8, label='L2 max/min ratio')
ax.plot(dimensions, ratios_l1, 's-', color=CYAN, linewidth=2, markersize=8, label='L1 max/min ratio')
ax.set_xlabel('Number of dimensions', fontsize=12)
ax.set_ylabel('Max distance / Min distance', fontsize=12)
ax.set_title('Curse of Dimensionality: Distance Contrast Fades',
             fontsize=13, fontweight='bold')
ax.legend(facecolor='#1a1a2e', edgecolor='#333', labelcolor=WHITE)
ax.set_xscale('log')
ax.grid(True, linewidth=0.3)

plt.tight_layout()
plt.savefig("fig5_curse_of_dimensionality.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig5_curse_of_dimensionality.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 9: Practical Application — Feature Selection with L1               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 9: Practical Application — Feature Selection")
print("=" * 60)

print("""
Scenario: Predicting house prices with 12 features.
Some features are useful, some are noise.

We'll simulate L1 regularization to see which features survive.
""")

feature_names = [
    "sq_footage", "bedrooms", "bathrooms", "lot_size",
    "year_built", "garage", "pool", "distance_school",
    "color_r", "color_g", "color_b", "house_number"
]

# True weights (only some features matter)
true_weights = np.array([
    0.8,   # sq_footage — strong predictor
    0.3,   # bedrooms — moderate
    0.25,  # bathrooms — moderate
    0.15,  # lot_size — small effect
    0.1,   # year_built — small effect
    0.2,   # garage — moderate
    0.05,  # pool — tiny effect
    -0.15, # distance_school — small negative
    0.0,   # color_r — irrelevant noise
    0.0,   # color_g — irrelevant noise
    0.0,   # color_b — irrelevant noise
    0.0,   # house_number — irrelevant noise
])

# Generate synthetic training data
np.random.seed(42)
n_samples = 200
X = np.random.randn(n_samples, 12)
y = X @ true_weights + np.random.randn(n_samples) * 0.1  # labels with noise

# Train with L1 regularization (proximal gradient descent)
w_est = np.zeros(12)
lr = 0.01
lambda_l1 = 0.02

for _ in range(500):
    # Gradient of MSE: (2/n) * X^T (Xw - y)
    grad = (2 / n_samples) * X.T @ (X @ w_est - y)
    # Gradient step
    w_est = w_est - lr * grad
    # Proximal (L1) step: soft thresholding
    w_est = np.sign(w_est) * np.maximum(np.abs(w_est) - lr * lambda_l1, 0)

print(f"  {'Feature':<18} {'True Weight':>12} {'After L1':>10} {'Selected':>10}")
print(f"  {'─'*18} {'─'*12} {'─'*10} {'─'*10}")

for name, tw, ew in zip(feature_names, true_weights, w_est):
    selected = "✓" if abs(ew) > 1e-10 else "✗"
    color_marker = "" if abs(tw) > 0 else " (noise)"
    print(f"  {name:<18} {tw:>12.2f} {ew:>10.3f} {selected:>10}{color_marker}")

n_selected = np.sum(np.abs(w_est) > 1e-10)
n_noise_removed = np.sum(np.abs(w_est[8:]) < 1e-10)  # last 4 are noise
print(f"\n  Features selected: {n_selected}/12")
print(f"  Noise features correctly removed: {n_noise_removed}/4")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS EXERCISES                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 2: Norm Comparison
  For v = (1, 1, 1, 1, 1, 1, 1, 1, 1, 1)  (10 ones):
  Compute L1, L2, and L∞ norms.
  What happens to the RATIO L1/L2 as you increase the dimension?
  
  Hint: for a vector of all ones in n dimensions:
    L1 = n, L2 = √n, L∞ = 1
    So L1/L2 = √n  (grows with dimension!)

✏️ EXERCISE 3: k-NN with Different Metrics
  Points:  A=(0,0), B=(3,0), C=(0,4), Query=(2,2)
  
  Compute the distance from Query to each point under L1, L2, L∞.
  Does the nearest neighbor change depending on the metric?

✏️ EXERCISE 4: Build a Simple Regularized Loss
  Given training data (x, y) = [(1, 2.1), (2, 3.9), (3, 6.2)],
  weights w = [slope, intercept], and predictions ŷ = slope * x + intercept:
  
  Compute:
  1. MSE (data loss) for w = [2.0, 0.1]
  2. L1 penalty: λ * ||w||₁ with λ = 0.5
  3. L2 penalty: λ * ||w||₂² with λ = 0.5
  4. Total loss for each regularization type
  
  Which regularization penalizes more heavily here?
""")

print("\n" + "=" * 60)
print("  Lab complete! Review all figures and try the exercises.")
print("  You now have the full NumPy toolkit for Week 1.")
print("=" * 60)
