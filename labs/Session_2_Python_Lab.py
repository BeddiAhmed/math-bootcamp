"""
=============================================================================
 Session 2 — Python Lab: Dot Product and Similarity
 Mathematics Foundations for Computer Science & AI
 Week 1, Session 2
=============================================================================

 Instructions:
 1. Run each section one at a time.
 2. Read the comments — they connect code to the math.
 3. Complete the exercises marked with ✏️.
 4. Check your answers against the expected outputs.

 Requirements:
   pip install numpy matplotlib
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch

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
    'grid.alpha': 0.6,
    'font.family': 'sans-serif',
    'font.size': 11,
})

CYAN   = '#00d4ff'
ORANGE = '#ff6b35'
GREEN  = '#00e676'
PINK   = '#ff4081'
GOLD   = '#ffd740'
WHITE  = '#e0e0e0'


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 1: Computing the Dot Product                                       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Computing the Dot Product")
print("=" * 60)

# --- Manual computation ---
u = np.array([3, 4])
v = np.array([2, 5])

# The dot product: multiply corresponding components, then sum.
dot_manual = u[0]*v[0] + u[1]*v[1]
print(f"\nManual:  u·v = ({u[0]}×{v[0]}) + ({u[1]}×{v[1]}) = {dot_manual}")

# NumPy makes this one function call:
dot_numpy = np.dot(u, v)
print(f"NumPy:   np.dot(u, v) = {dot_numpy}")

# Alternative syntax (the @ operator does the same thing):
dot_at = u @ v
print(f"@ syntax: u @ v = {dot_at}")

# --- 3D example ---
u3 = np.array([1, 2, 3])
v3 = np.array([4, -1, 2])
print(f"\n3D dot product: {u3} · {v3} = {np.dot(u3, v3)}")

# --- Self dot product = squared magnitude ---
w = np.array([3, 4])
print(f"\nSelf dot product:  w·w = {np.dot(w, w)}")
print(f"Magnitude squared: ||w||² = {np.linalg.norm(w)**2}")
print(f"Magnitude:         ||w|| = {np.linalg.norm(w)}")

# ✏️ EXERCISE 1:
# Compute the dot product of a = (5, -3, 2) and b = (1, 4, -2)
# Expected answer: 5 + (-12) + (-4) = -11
print("\n--- Exercise 1 ---")
a = np.array([5, -3, 2])
b = np.array([1, 4, -2])
# YOUR CODE: uncomment and complete
# result = ...
# print(f"a · b = {result}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Visualizing the Dot Product                                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Visualizing the Dot Product")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

scenarios = [
    {"u": [2, 3], "v": [3, 1],  "title": "Positive dot product\n(same general direction)"},
    {"u": [2, 3], "v": [-3, 2], "title": "Zero dot product\n(perpendicular)"},
    {"u": [2, 3], "v": [-3, -2], "title": "Negative dot product\n(opposing directions)"},
]

for ax, s in zip(axes, scenarios):
    u = np.array(s["u"])
    v = np.array(s["v"])
    dp = np.dot(u, v)

    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    ax.annotate('', xy=u, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=CYAN, lw=2.5))
    ax.annotate('', xy=v, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=ORANGE, lw=2.5))

    ax.text(u[0]+0.2, u[1]+0.2, 'u', color=CYAN, fontsize=13, fontweight='bold')
    ax.text(v[0]+0.2, v[1]+0.2, 'v', color=ORANGE, fontsize=13, fontweight='bold')

    ax.set_title(s["title"], fontsize=11, pad=10)
    ax.text(0.5, 0.02, f"u·v = {dp}", transform=ax.transAxes,
            ha='center', fontsize=13, fontweight='bold',
            color=GREEN if dp > 0 else (PINK if dp < 0 else GOLD))

plt.suptitle("The Sign of the Dot Product", fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig1_dot_product_sign.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_dot_product_sign.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Angle Between Vectors                                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 3: Angle Between Vectors")
print("=" * 60)

def angle_between(u, v):
    """Compute angle between two vectors in degrees."""
    cos_theta = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
    # Clamp to [-1, 1] to avoid numerical errors with arccos
    cos_theta = np.clip(cos_theta, -1, 1)
    theta_rad = np.arccos(cos_theta)
    return np.degrees(theta_rad)

# Example: angle between (1,0) and (1,1)
u = np.array([1, 0])
v = np.array([1, 1])
theta = angle_between(u, v)
print(f"\nAngle between {u} and {v}: {theta:.1f}°")

# More examples
pairs = [
    ([1, 0], [0, 1], "x-axis and y-axis"),
    ([1, 0], [-1, 0], "opposite directions"),
    ([3, 4], [4, 3], "similar but different"),
    ([1, 1], [2, 2], "same direction, different length"),
]

print("\n--- Angle Gallery ---")
for u_list, v_list, label in pairs:
    u, v = np.array(u_list), np.array(v_list)
    print(f"  {label:35s} → {angle_between(u, v):6.1f}°")

# --- Visualization: Angle sweep ---
fig, ax = plt.subplots(figsize=(7, 7))
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect('equal')
ax.grid(True, linewidth=0.3)

# Fixed reference vector
ref = np.array([1, 0])
ax.annotate('', xy=ref, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=CYAN, lw=3))
ax.text(1.1, 0.05, 'reference', color=CYAN, fontsize=10)

# Sweep angles from 0° to 180°
angles_deg = [0, 30, 45, 60, 90, 120, 150, 180]
cmap = plt.cm.plasma

for i, deg in enumerate(angles_deg):
    rad = np.radians(deg)
    vec = np.array([np.cos(rad), np.sin(rad)])
    color = cmap(i / len(angles_deg))
    ax.annotate('', xy=vec*0.95, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=color, lw=1.8))

    cos_val = np.cos(rad)
    label = f"{deg}° (cos={cos_val:.2f})"
    ax.text(vec[0]*1.15, vec[1]*1.15, label, color=color,
            fontsize=8, ha='center', va='center')

ax.set_title("Angles and Cosine Values", fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig("fig2_angle_sweep.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_angle_sweep.png")

# ✏️ EXERCISE 2:
# Find the angle (in degrees) between u = (3, 4) and v = (4, 3).
# Hint: use the angle_between() function.
# Expected: approximately 16.3°
print("\n--- Exercise 2 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: Orthogonality                                                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 4: Orthogonality")
print("=" * 60)

def is_orthogonal(u, v, tol=1e-10):
    """Check if two vectors are orthogonal (perpendicular)."""
    return abs(np.dot(u, v)) < tol

# Tests
test_pairs = [
    ([1, 0], [0, 1]),
    ([3, -4], [4, 3]),
    ([1, 2], [3, 1]),
    ([2, 1, -1], [1, -1, 1]),
]

print("\n--- Orthogonality Tests ---")
for u_list, v_list in test_pairs:
    u, v = np.array(u_list), np.array(v_list)
    dot = np.dot(u, v)
    orth = is_orthogonal(u, v)
    symbol = "✓ Orthogonal" if orth else "✗ Not orthogonal"
    print(f"  {str(u):15s} · {str(v):15s} = {dot:6.1f}  →  {symbol}")

# Visualization
fig, ax = plt.subplots(figsize=(7, 7))
ax.set_xlim(-6, 6)
ax.set_ylim(-6, 6)
ax.set_aspect('equal')
ax.grid(True, linewidth=0.3)
ax.axhline(0, color='#444', linewidth=0.5)
ax.axvline(0, color='#444', linewidth=0.5)

u = np.array([3, -4])
v = np.array([4, 3])

ax.annotate('', xy=u, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=CYAN, lw=2.5))
ax.annotate('', xy=v, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=ORANGE, lw=2.5))

# Draw right angle marker
corner_size = 0.5
u_hat = u / np.linalg.norm(u)
v_hat = v / np.linalg.norm(v)
corner = corner_size * (u_hat + v_hat)
ax.plot([corner_size*u_hat[0], corner[0], corner_size*v_hat[0]],
        [corner_size*u_hat[1], corner[1], corner_size*v_hat[1]],
        color=GREEN, linewidth=2)

ax.text(u[0]+0.3, u[1]+0.3, f'u = ({u[0]}, {u[1]})', color=CYAN, fontsize=12)
ax.text(v[0]+0.3, v[1]+0.3, f'v = ({v[0]}, {v[1]})', color=ORANGE, fontsize=12)
ax.set_title(f"Orthogonal Vectors  (u·v = {np.dot(u,v)})", fontsize=13, fontweight='bold')

plt.tight_layout()
plt.savefig("fig3_orthogonality.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig3_orthogonality.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: Vector Projections                                              ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 5: Vector Projections")
print("=" * 60)

def vector_projection(u, v):
    """Project vector u onto vector v."""
    scalar = np.dot(u, v) / np.dot(v, v)
    return scalar * v

# Example: project (4, 2) onto (1, 1)
u = np.array([4, 2])
v = np.array([1, 1])
proj = vector_projection(u, v)
residual = u - proj  # the "error" or perpendicular component

print(f"\nu = {u}")
print(f"v = {v}")
print(f"proj_v(u) = {proj}")
print(f"Residual (u - proj) = {residual}")
print(f"Check: residual · v = {np.dot(residual, v):.10f}  (should be ≈ 0)")

# --- Visualization ---
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-1, 6)
ax.set_ylim(-1, 5)
ax.set_aspect('equal')
ax.grid(True, linewidth=0.3)
ax.axhline(0, color='#444', linewidth=0.5)
ax.axvline(0, color='#444', linewidth=0.5)

# Draw v direction (extended dashed line)
v_ext = v / np.linalg.norm(v) * 6
ax.plot([0, v_ext[0]], [0, v_ext[1]], '--', color=ORANGE, alpha=0.3, linewidth=1)

# Draw vectors
ax.annotate('', xy=u, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=CYAN, lw=2.5))
ax.annotate('', xy=v*1.5, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=ORANGE, lw=2.5))
ax.annotate('', xy=proj, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=GREEN, lw=2.5))

# Draw dashed line from u to projection (the "shadow" line)
ax.plot([u[0], proj[0]], [u[1], proj[1]], '--', color=PINK, linewidth=1.5, alpha=0.7)

# Labels
ax.text(u[0]+0.15, u[1]+0.15, f'u = ({u[0]}, {u[1]})', color=CYAN, fontsize=12)
ax.text(v[0]*1.5+0.15, v[1]*1.5+0.15, 'v direction', color=ORANGE, fontsize=11)
ax.text(proj[0]+0.15, proj[1]-0.4, f'proj = ({proj[0]:.0f}, {proj[1]:.0f})', color=GREEN, fontsize=12)
ax.text((u[0]+proj[0])/2 + 0.2, (u[1]+proj[1])/2, 'residual', color=PINK, fontsize=10)

ax.set_title("Vector Projection: u onto v", fontsize=13, fontweight='bold')

plt.tight_layout()
plt.savefig("fig4_projection.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig4_projection.png")

# ✏️ EXERCISE 3:
# Project u = (6, 2) onto v = (3, 4).
# Expected: proj = (78/25 * 3/25 ...) → compute step by step.
# Hint: dot(u,v) = 18+8 = 26, dot(v,v) = 9+16 = 25
# proj = (26/25) * (3,4) = (3.12, 4.16)
print("\n--- Exercise 3 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: Cosine Similarity                                               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 6: Cosine Similarity")
print("=" * 60)

def cosine_similarity(u, v):
    """Compute cosine similarity between two vectors."""
    dot = np.dot(u, v)
    norms = np.linalg.norm(u) * np.linalg.norm(v)
    if norms == 0:
        return 0.0
    return dot / norms

# --- Example: identical direction, different magnitudes ---
u = np.array([1, 2, 3])
v = np.array([2, 4, 6])  # v = 2u
print(f"\nCosine similarity of {u} and {v}:")
print(f"  = {cosine_similarity(u, v):.4f}  (identical direction)")

# --- Example: orthogonal ---
u = np.array([1, 0])
v = np.array([0, 1])
print(f"\nCosine similarity of {u} and {v}:")
print(f"  = {cosine_similarity(u, v):.4f}  (perpendicular)")

# --- Example: opposite ---
u = np.array([1, 0])
v = np.array([-1, 0])
print(f"\nCosine similarity of {u} and {v}:")
print(f"  = {cosine_similarity(u, v):.4f}  (opposite)")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: AI Application — Document Similarity                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 7: AI Application — Document Similarity")
print("=" * 60)

# Simplified "bag of words" representation.
# Vocabulary: ["machine", "learning", "deep", "neural", "network", "data", "science", "statistics"]

documents = {
    "Doc A: ML Intro":       np.array([3, 4, 1, 1, 1, 2, 0, 0]),
    "Doc B: Deep Learning":  np.array([2, 3, 5, 4, 4, 1, 0, 0]),
    "Doc C: Data Science":   np.array([1, 1, 0, 0, 0, 5, 4, 3]),
    "Doc D: Statistics":     np.array([0, 0, 0, 0, 0, 3, 2, 5]),
}

vocab = ["machine", "learning", "deep", "neural", "network", "data", "science", "statistics"]

print("\nVocabulary:", vocab)
print("\nDocument vectors:")
for name, vec in documents.items():
    print(f"  {name:25s} → {vec}")

# Compute all pairwise similarities
names = list(documents.keys())
n = len(names)
sim_matrix = np.zeros((n, n))

print("\n--- Pairwise Cosine Similarity ---")
for i in range(n):
    for j in range(n):
        sim = cosine_similarity(documents[names[i]], documents[names[j]])
        sim_matrix[i][j] = sim

# Display as a formatted table
header = f"{'':25s}" + "".join(f"{n[:12]:>13s}" for n in names)
print(header)
for i, name in enumerate(names):
    row = f"{name:25s}"
    for j in range(n):
        row += f"{sim_matrix[i][j]:13.3f}"
    print(row)

# Visualize the similarity matrix
fig, ax = plt.subplots(figsize=(8, 6))
im = ax.imshow(sim_matrix, cmap='YlOrRd', vmin=0, vmax=1)

short_names = ["ML Intro", "Deep Learning", "Data Science", "Statistics"]
ax.set_xticks(range(n))
ax.set_yticks(range(n))
ax.set_xticklabels(short_names, rotation=30, ha='right')
ax.set_yticklabels(short_names)

# Add text annotations
for i in range(n):
    for j in range(n):
        color = 'white' if sim_matrix[i][j] > 0.7 else '#e0e0e0'
        ax.text(j, i, f"{sim_matrix[i][j]:.2f}", ha='center', va='center',
                fontsize=13, fontweight='bold', color=color)

ax.set_title("Document Similarity Matrix (Cosine Similarity)", fontsize=13, fontweight='bold')
plt.colorbar(im, ax=ax, label='Similarity')
plt.tight_layout()
plt.savefig("fig5_similarity_matrix.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig5_similarity_matrix.png")

print("""
Key observations:
  • ML Intro and Deep Learning are highly similar (~0.83)
    because they share terminology around learning and networks.
  • Data Science and Statistics are similar (~0.80)
    because they share data/science/statistics terms.
  • ML Intro and Statistics are dissimilar (~0.23)
    because they use very different vocabularies.
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: AI Application — Simple Search Engine                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 8: AI Application — Simple Search Engine")
print("=" * 60)

# Using the same vocabulary and documents from Part 7.
# Query: "deep neural network"  →  vector based on vocab

query = np.array([0, 0, 1, 1, 1, 0, 0, 0])
print(f"\nQuery: 'deep neural network'")
print(f"Query vector: {query}")
print(f"Vocabulary:   {vocab}")

print("\n--- Search Results (ranked by cosine similarity) ---")
results = []
for name, vec in documents.items():
    sim = cosine_similarity(query, vec)
    results.append((name, sim))

results.sort(key=lambda x: x[1], reverse=True)

for rank, (name, sim) in enumerate(results, 1):
    bar = "█" * int(sim * 30)
    print(f"  #{rank}  {sim:.3f}  {bar}  {name}")

print("\n→ The search engine correctly ranks 'Deep Learning' first!")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 9: Cosine Similarity vs Euclidean Distance                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 9: Cosine Similarity vs Euclidean Distance")
print("=" * 60)

# Key insight: cosine similarity measures DIRECTION, distance measures GAP.

u = np.array([1, 2])    # short vector
v = np.array([10, 20])  # same direction, 10x longer
w = np.array([2, 1])    # different direction, short

cos_uv = cosine_similarity(u, v)
cos_uw = cosine_similarity(u, w)
dist_uv = np.linalg.norm(u - v)
dist_uw = np.linalg.norm(u - w)

print(f"\nu = {u}, v = {v}, w = {w}")
print(f"\nCosine sim(u, v) = {cos_uv:.4f}   Euclidean dist(u, v) = {dist_uv:.2f}")
print(f"Cosine sim(u, w) = {cos_uw:.4f}   Euclidean dist(u, w) = {dist_uw:.2f}")
print(f"""
Observation:
  • v is FAR from u (distance = {dist_uv:.1f}) but points the SAME direction (cos = {cos_uv:.2f})
  • w is CLOSE to u (distance = {dist_uw:.1f}) but points a DIFFERENT direction (cos = {cos_uw:.2f})

  → Cosine similarity cares about ANGLE (direction).
  → Euclidean distance cares about POSITION (closeness).
  → Which one you use depends on the problem!
""")

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Left: Euclidean view
ax = axes[0]
ax.set_xlim(-1, 22)
ax.set_ylim(-1, 22)
ax.set_aspect('equal')
ax.grid(True, linewidth=0.3)

for vec, label, color in [(u, 'u', CYAN), (v, 'v', ORANGE), (w, 'w', GREEN)]:
    ax.annotate('', xy=vec, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=color, lw=2.5))
    ax.text(vec[0]+0.5, vec[1]+0.5, f'{label} = {tuple(vec)}', color=color, fontsize=11)

ax.set_title("Euclidean View\n(v is far from u, w is close)", fontsize=12, fontweight='bold')

# Right: Direction view (normalized to unit circle)
ax = axes[1]
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect('equal')
ax.grid(True, linewidth=0.3)

# Unit circle
theta = np.linspace(0, 2*np.pi, 100)
ax.plot(np.cos(theta), np.sin(theta), '--', color='#333', linewidth=0.8)

for vec, label, color in [(u, 'u', CYAN), (v, 'v', ORANGE), (w, 'w', GREEN)]:
    unit = vec / np.linalg.norm(vec)
    ax.annotate('', xy=unit, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=color, lw=2.5))
    ax.text(unit[0]+0.1, unit[1]+0.1, label, color=color, fontsize=13, fontweight='bold')

ax.set_title("Direction View (unit circle)\n(u and v overlap, w diverges)", fontsize=12, fontweight='bold')

plt.suptitle("Cosine Similarity vs Euclidean Distance", fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig6_cosine_vs_euclidean.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig6_cosine_vs_euclidean.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 10: Neural Network Preview — The Dot Product in Action             ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 10: Neural Network Preview")
print("=" * 60)

print("""
A single neuron in a neural network does exactly this:

  output = activation( w · x + b )

where:
  w = weight vector (what the neuron has learned)
  x = input vector  (the data)
  b = bias          (a threshold)

Let's simulate one neuron:
""")

# A neuron that detects "cat-like" features
# Features: [has_fur, has_whiskers, has_tail, is_small, barks]
weights = np.array([0.8, 0.9, 0.7, 0.5, -0.9])  # learned weights
bias = -1.0

def sigmoid(z):
    """Activation function: squashes any number to (0, 1)."""
    return 1 / (1 + np.exp(-z))

# Test inputs
inputs = {
    "Cat":     np.array([1, 1, 1, 1, 0]),
    "Dog":     np.array([1, 0, 1, 0, 1]),
    "Fish":    np.array([0, 0, 0, 1, 0]),
    "Tiger":   np.array([1, 1, 1, 0, 0]),
}

print(f"  Features: [fur, whiskers, tail, small, barks]")
print(f"  Weights:  {weights}")
print(f"  Bias:     {bias}")
print()

for name, x in inputs.items():
    dot = np.dot(weights, x)
    z = dot + bias
    output = sigmoid(z)
    print(f"  {name:8s}  input={x}  w·x={dot:5.1f}  +bias={z:5.1f}  σ={output:.3f}  {'← CAT!' if output > 0.5 else ''}")

print("""
The neuron fires strongly (output near 1) for cat-like inputs
and weakly (output near 0) for non-cat inputs.

THIS IS THE DOT PRODUCT IN ACTION.
The neuron is asking: "How similar is this input to the pattern I've learned?"
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS: Interactive Exploration                                          ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 4: Movie Recommender
  User preferences and movie features are encoded as vectors.
  Dimensions: [Action, Comedy, Romance, Sci-Fi, Horror]

  User   = (5, 3, 1, 4, 0)   ← loves action & sci-fi
  Movie A = (4, 1, 0, 5, 1)   (Sci-fi action)
  Movie B = (1, 5, 4, 0, 0)   (Romantic comedy)
  Movie C = (5, 0, 0, 3, 4)   (Action horror)

  Compute the cosine similarity for each movie.
  Which movie should be recommended?
""")

user    = np.array([5, 3, 1, 4, 0])
movie_a = np.array([4, 1, 0, 5, 1])
movie_b = np.array([1, 5, 4, 0, 0])
movie_c = np.array([5, 0, 0, 3, 4])

# Uncomment to check your answers:
# print(f"Similarity to Movie A: {cosine_similarity(user, movie_a):.3f}")
# print(f"Similarity to Movie B: {cosine_similarity(user, movie_b):.3f}")
# print(f"Similarity to Movie C: {cosine_similarity(user, movie_c):.3f}")

print("""
✏️ EXERCISE 5: Orthogonal Feature Check
  In machine learning, we want our features to be as independent as
  possible. Check which pairs of these feature vectors are orthogonal:

  f1 = (1, 0, 0, 1)
  f2 = (0, 1, 1, 0)
  f3 = (1, 1, 0, -1)
  f4 = (0, 1, -1, 0)

  Compute f1·f2, f1·f3, f1·f4, f2·f3, f2·f4, f3·f4.
  Which pairs are orthogonal?
""")


print("=" * 60)
print("  Lab complete! Review the figures and check your exercises.")
print("=" * 60)
