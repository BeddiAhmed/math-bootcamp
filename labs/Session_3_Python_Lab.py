"""
=============================================================================
 Session 3 — Python Lab: Cross Product, Lines, and Planes
 Mathematics Foundations for Computer Science & AI
 Week 1, Session 3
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
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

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
    'grid.alpha': 0.4,
    'font.family': 'sans-serif',
    'font.size': 11,
})

CYAN   = '#00d4ff'
ORANGE = '#ff6b35'
GREEN  = '#00e676'
PINK   = '#ff4081'
GOLD   = '#ffd740'
WHITE  = '#e0e0e0'
PURPLE = '#b388ff'


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 1: Computing the Cross Product                                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Computing the Cross Product")
print("=" * 60)

# --- Manual computation ---
u = np.array([1, 2, 3])
v = np.array([4, 5, 6])

# Component-by-component (the determinant method):
i_comp = u[1]*v[2] - u[2]*v[1]   # u2*v3 - u3*v2
j_comp = -(u[0]*v[2] - u[2]*v[0])  # -(u1*v3 - u3*v1)  ← NOTE THE MINUS!
k_comp = u[0]*v[1] - u[1]*v[0]   # u1*v2 - u2*v1

cross_manual = np.array([i_comp, j_comp, k_comp])
print(f"\nManual:   u × v = ({i_comp}, {j_comp}, {k_comp})")

# NumPy makes this one function call:
cross_numpy = np.cross(u, v)
print(f"NumPy:    np.cross(u, v) = {cross_numpy}")

# --- Verify perpendicularity ---
print(f"\nVerify perpendicularity:")
print(f"  u · (u × v) = {np.dot(u, cross_numpy)}  (should be 0)")
print(f"  v · (u × v) = {np.dot(v, cross_numpy)}  (should be 0)")

# --- Anti-commutativity ---
print(f"\nAnti-commutativity:")
print(f"  u × v = {np.cross(u, v)}")
print(f"  v × u = {np.cross(v, u)}")
print(f"  They are negatives of each other: {np.allclose(np.cross(u, v), -np.cross(v, u))}")

# --- Standard basis ---
i_hat = np.array([1, 0, 0])
j_hat = np.array([0, 1, 0])
k_hat = np.array([0, 0, 1])

print(f"\nStandard basis cross products:")
print(f"  î × ĵ = {np.cross(i_hat, j_hat)}  (= k̂)")
print(f"  ĵ × k̂ = {np.cross(j_hat, k_hat)}  (= î)")
print(f"  k̂ × î = {np.cross(k_hat, i_hat)}  (= ĵ)")

# ✏️ EXERCISE 1:
# Compute the cross product of a = (2, 3, 1) and b = (1, -1, 2).
# Do it manually first, then verify with np.cross.
# Expected: (7, -3, -5)
print("\n--- Exercise 1 ---")
a = np.array([2, 3, 1])
b = np.array([1, -1, 2])
# YOUR CODE: compute manually, then verify
# i_comp = ...
# j_comp = ...
# k_comp = ...
# print(f"Manual: ({i_comp}, {j_comp}, {k_comp})")
# print(f"NumPy:  {np.cross(a, b)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Visualizing the Cross Product in 3D                             ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Visualizing the Cross Product in 3D")
print("=" * 60)

u = np.array([2, 0, 0])
v = np.array([0, 3, 0])
w = np.cross(u, v)

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('#0a0a14')

origin = np.array([0, 0, 0])

# Draw vectors
for vec, color, label in [(u, CYAN, 'u'), (v, ORANGE, 'v'), (w, GREEN, 'u × v')]:
    ax.quiver(*origin, *vec, color=color, linewidth=3, arrow_length_ratio=0.12)
    ax.text(*(vec * 1.15), label, color=color, fontsize=13, fontweight='bold')

# Draw parallelogram
parallelogram = np.array([origin, u, u + v, v])
poly = Poly3DCollection([parallelogram], alpha=0.2, facecolor=GOLD, edgecolor=GOLD, linewidth=1.5)
ax.add_collection3d(poly)

# Labels and formatting
ax.set_xlabel('X', fontsize=11)
ax.set_ylabel('Y', fontsize=11)
ax.set_zlabel('Z', fontsize=11)
ax.set_xlim([-1, 4])
ax.set_ylim([-1, 4])
ax.set_zlim([-1, 8])

area = np.linalg.norm(w)
ax.set_title(f"Cross Product: u × v = {tuple(w)}\n||u × v|| = {area:.0f} (area of parallelogram)",
             fontsize=13, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig("fig1_cross_product_3d.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_cross_product_3d.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Area Computation                                                ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 3: Area Computation")
print("=" * 60)

def parallelogram_area(u, v):
    """Area of the parallelogram spanned by u and v."""
    return np.linalg.norm(np.cross(u, v))

def triangle_area(u, v):
    """Area of the triangle spanned by u and v."""
    return 0.5 * parallelogram_area(u, v)

def triangle_area_from_points(A, B, C):
    """Area of triangle with vertices A, B, C."""
    return triangle_area(B - A, C - A)

# Example: right triangle
P = np.array([0, 0, 0])
Q = np.array([3, 0, 0])
R = np.array([0, 4, 0])

area = triangle_area_from_points(P, Q, R)
print(f"\nTriangle P={P}, Q={Q}, R={R}")
print(f"  Cross product method: area = {area}")
print(f"  Classic formula (½bh): area = {0.5 * 3 * 4}")

# More general triangle
A = np.array([1, 2, 3])
B = np.array([4, -1, 2])
C = np.array([2, 5, -1])
area = triangle_area_from_points(A, B, C)
print(f"\nGeneral triangle A={A}, B={B}, C={C}")
print(f"  Area = {area:.3f}")

# ✏️ EXERCISE 2:
# Find the area of the triangle with vertices:
# A = (1, 0, 0), B = (0, 2, 0), C = (0, 0, 3)
# Expected: area = ½ * ||(−1,2,0) × (−1,0,3)|| = ½ * ||(6, 3, 2)|| = ½ * 7 = 3.5
print("\n--- Exercise 2 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: Parallel vs Perpendicular Detection                             ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 4: Parallel vs Perpendicular Detection")
print("=" * 60)

def classify_vectors(u, v, tol=1e-10):
    """Classify the relationship between two 3D vectors."""
    dot_val = np.dot(u, v)
    cross_val = np.cross(u, v)
    cross_mag = np.linalg.norm(cross_val)

    if cross_mag < tol:
        return "PARALLEL (cross product ≈ 0)"
    elif abs(dot_val) < tol:
        return "PERPENDICULAR (dot product ≈ 0)"
    else:
        return f"GENERAL (dot={dot_val:.1f}, |cross|={cross_mag:.1f})"

test_pairs = [
    ([1, 2, 3], [2, 4, 6],    "Parallel (v = 2u)"),
    ([1, 0, 0], [0, 1, 0],    "Perpendicular (î and ĵ)"),
    ([1, 2, 3], [4, 5, 6],    "General"),
    ([3, -1, 2], [-6, 2, -4], "Anti-parallel (v = -2u)"),
]

print()
for u_list, v_list, desc in test_pairs:
    u, v = np.array(u_list), np.array(v_list)
    result = classify_vectors(u, v)
    print(f"  {desc:30s} → {result}")

print("""
Key insight for ML/AI:
  • Dot product = 0 → vectors are perpendicular (independent features)
  • Cross product = 0 → vectors are parallel (redundant features)
  • Both tools together fully characterize 3D vector relationships.
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: Lines in Space                                                  ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 5: Lines in Space")
print("=" * 60)

def parametric_line(P0, d, t):
    """Evaluate a parametric line at parameter t.
    r(t) = P0 + t * d
    """
    return P0 + t * d

# Line through (1, 2, 3) with direction (2, -1, 4)
P0 = np.array([1, 2, 3])
d  = np.array([2, -1, 4])

print(f"\nLine: r(t) = {P0} + t·{d}")
print("\nPoints on the line:")
for t in [-1, 0, 0.5, 1, 2]:
    point = parametric_line(P0, d, t)
    print(f"  t = {t:4.1f}  →  {point}")

# Line through two points
A = np.array([1, 0, 2])
B = np.array([4, 3, -1])
direction = B - A
print(f"\nLine through A={A} and B={B}:")
print(f"  Direction: B - A = {direction}")
print(f"  r(t) = {A} + t·{direction}")
print(f"  At t=0: {parametric_line(A, direction, 0)} (= A ✓)")
print(f"  At t=1: {parametric_line(A, direction, 1)} (= B ✓)")

# --- Visualization: Line in 3D ---
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('#0a0a14')

t_vals = np.linspace(-0.5, 1.5, 50)
line_points = np.array([parametric_line(A, direction, t) for t in t_vals])

ax.plot(line_points[:, 0], line_points[:, 1], line_points[:, 2],
        color=CYAN, linewidth=2, label='Line r(t)')

# Mark specific points
for t, color, label in [(0, ORANGE, 'A (t=0)'), (1, GREEN, 'B (t=1)'), (0.5, GOLD, 'Midpoint (t=0.5)')]:
    pt = parametric_line(A, direction, t)
    ax.scatter(*pt, color=color, s=80, zorder=5)
    ax.text(pt[0]+0.2, pt[1]+0.2, pt[2]+0.2, label, color=color, fontsize=10)

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title("Parametric Line Through Two Points", fontsize=13, fontweight='bold', pad=20)
ax.legend(facecolor='#1a1a2e', edgecolor='#333', labelcolor=WHITE)

plt.tight_layout()
plt.savefig("fig2_parametric_line.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_parametric_line.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: Planes in Space                                                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 6: Planes in Space")
print("=" * 60)

def plane_from_point_and_normal(P0, n):
    """Return plane coefficients (a, b, c, d) from ax + by + cz = d."""
    d = np.dot(n, P0)
    return (*n, d)

def point_on_plane(point, a, b, c, d, tol=1e-10):
    """Check if a point lies on the plane ax + by + cz = d."""
    return abs(a*point[0] + b*point[1] + c*point[2] - d) < tol

def plane_from_three_points(A, B, C):
    """Find plane equation through three points."""
    AB = B - A
    AC = C - A
    n = np.cross(AB, AC)
    d = np.dot(n, A)
    return (*n, d)

# Example: plane through (1, 2, 3) with normal (2, -1, 5)
P0 = np.array([1, 2, 3])
n  = np.array([2, -1, 5])
a, b, c, d = plane_from_point_and_normal(P0, n)
print(f"\nPlane through P0={P0} with normal n={n}:")
print(f"  {a}x + ({b})y + {c}z = {d}")
print(f"  Verify P0 is on plane: {point_on_plane(P0, a, b, c, d)}")

# Plane through three points
A = np.array([1, 0, 0])
B = np.array([0, 1, 0])
C = np.array([0, 0, 1])
a, b, c, d = plane_from_three_points(A, B, C)
print(f"\nPlane through A={A}, B={B}, C={C}:")
print(f"  {a}x + {b}y + {c}z = {d}")
print(f"  Verify A on plane: {point_on_plane(A, a, b, c, d)}")
print(f"  Verify B on plane: {point_on_plane(B, a, b, c, d)}")
print(f"  Verify C on plane: {point_on_plane(C, a, b, c, d)}")

# --- Visualization: Plane with normal vector ---
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('#0a0a14')

# Create mesh for the plane x + y + z = 1
xx, yy = np.meshgrid(np.linspace(-0.5, 1.5, 20), np.linspace(-0.5, 1.5, 20))
zz = 1 - xx - yy

ax.plot_surface(xx, yy, zz, alpha=0.25, color=CYAN, edgecolor='none')

# Plot the three defining points
for pt, label, color in [(A, 'A', ORANGE), (B, 'B', GREEN), (C, 'C', PINK)]:
    ax.scatter(*pt, color=color, s=100, zorder=5)
    ax.text(pt[0]+0.05, pt[1]+0.05, pt[2]+0.1, label, color=color, fontsize=13, fontweight='bold')

# Plot normal vector from centroid of triangle
centroid = (A + B + C) / 3
normal = np.array([1, 1, 1])
normal_unit = normal / np.linalg.norm(normal)
ax.quiver(*centroid, *(normal_unit * 0.6), color=GOLD, linewidth=3, arrow_length_ratio=0.15)
ax.text(*(centroid + normal_unit * 0.7), 'n̂', color=GOLD, fontsize=14, fontweight='bold')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title("Plane x + y + z = 1 with Normal Vector", fontsize=13, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig("fig3_plane.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig3_plane.png")

# ✏️ EXERCISE 3:
# Find the plane through A=(2,0,0), B=(0,3,0), C=(0,0,6).
# Expected normal: AB×AC, which gives (18, 12, 6) → simplifies to 3x + 2y + z = 6
print("\n--- Exercise 3 ---")
# YOUR CODE HERE


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: Distance from Point to Plane                                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 7: Distance from Point to Plane")
print("=" * 60)

def point_to_plane_distance(point, a, b, c, d):
    """Distance from a point to the plane ax + by + cz = d."""
    numerator = abs(a*point[0] + b*point[1] + c*point[2] - d)
    denominator = np.sqrt(a**2 + b**2 + c**2)
    return numerator / denominator

# Example
Q = np.array([3, 1, -2])
a, b, c, d = 2, -1, 2, 4

dist = point_to_plane_distance(Q, a, b, c, d)
print(f"\nDistance from Q={Q} to plane {a}x + ({b})y + {c}z = {d}:")
print(f"  = |{a}({Q[0]}) + ({b})({Q[1]}) + {c}({Q[2]}) - {d}| / √({a}² + ({b})² + {c}²)")
print(f"  = |{a*Q[0] + b*Q[1] + c*Q[2] - d}| / {np.sqrt(a**2+b**2+c**2):.1f}")
print(f"  = {dist:.1f}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: Application — Surface Normals and Lighting                      ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 8: Application — Surface Normals and Lighting")
print("=" * 60)

print("""
In computer graphics, the brightness of a surface depends on:

  brightness = max(0, n̂ · L̂)

where:
  n̂ = unit normal to the surface (computed via cross product)
  L̂ = unit vector toward the light source

Let's simulate this for several triangles with different orientations.
""")

def compute_normal(A, B, C):
    """Compute the unit normal of a triangle."""
    AB = B - A
    AC = C - A
    n = np.cross(AB, AC)
    norm = np.linalg.norm(n)
    if norm == 0:
        return np.array([0, 0, 0])
    return n / norm

def lambertian_brightness(normal, light_dir):
    """Compute Lambertian shading brightness."""
    return max(0, np.dot(normal, light_dir))

# Light coming from above-right
light = np.array([0.5, 0.3, 0.8])
light = light / np.linalg.norm(light)

# Several triangles with different orientations
triangles = {
    "Facing up": {
        "A": np.array([0, 0, 0]),
        "B": np.array([1, 0, 0]),
        "C": np.array([0, 1, 0]),
    },
    "Tilted 45°": {
        "A": np.array([0, 0, 0]),
        "B": np.array([1, 0, 0]),
        "C": np.array([0, 0.707, 0.707]),
    },
    "Facing sideways": {
        "A": np.array([0, 0, 0]),
        "B": np.array([0, 1, 0]),
        "C": np.array([0, 0, 1]),
    },
    "Facing down": {
        "A": np.array([0, 0, 0]),
        "B": np.array([0, 1, 0]),
        "C": np.array([1, 0, 0]),
    },
}

print(f"  Light direction: L̂ = ({light[0]:.2f}, {light[1]:.2f}, {light[2]:.2f})\n")

brightness_values = []
for name, tri in triangles.items():
    n = compute_normal(tri["A"], tri["B"], tri["C"])
    brightness = lambertian_brightness(n, light)
    brightness_values.append(brightness)
    bar = "█" * int(brightness * 30)
    print(f"  {name:20s}  n̂ = ({n[0]:5.2f}, {n[1]:5.2f}, {n[2]:5.2f})  brightness = {brightness:.3f}  {bar}")

# --- Visualization: Shaded triangles ---
fig = plt.figure(figsize=(14, 6))

for idx, (name, tri) in enumerate(triangles.items()):
    ax = fig.add_subplot(1, 4, idx+1, projection='3d')
    ax.set_facecolor('#0a0a14')

    A, B, C = tri["A"], tri["B"], tri["C"]
    n = compute_normal(A, B, C)
    brightness = brightness_values[idx]

    # Color based on brightness
    r = int(brightness * 100 + 50)
    g = int(brightness * 180 + 30)
    b_color = int(brightness * 255)
    face_color = f"#{min(r,255):02x}{min(g,255):02x}{min(b_color,255):02x}"

    verts = [np.array([A, B, C])]
    poly = Poly3DCollection(verts, alpha=0.8, facecolor=face_color,
                            edgecolor=WHITE, linewidth=1.5)
    ax.add_collection3d(poly)

    # Normal arrow
    centroid = (A + B + C) / 3
    ax.quiver(*centroid, *(n * 0.5), color=GOLD, linewidth=2, arrow_length_ratio=0.2)

    ax.set_xlim([-0.3, 1.3])
    ax.set_ylim([-0.3, 1.3])
    ax.set_zlim([-0.3, 1.3])
    ax.set_title(f"{name}\n{brightness:.2f}", fontsize=10, fontweight='bold')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])

plt.suptitle("Lambertian Shading: Brightness Depends on Surface Normal vs Light Direction",
             fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig4_lighting.png", dpi=150, bbox_inches='tight')
plt.show()
print("\n→ Figure saved: fig4_lighting.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 9: Application — Ray-Plane Intersection                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 9: Application — Ray-Plane Intersection")
print("=" * 60)

def ray_plane_intersect(ray_origin, ray_dir, plane_point, plane_normal):
    """Find where a ray intersects a plane.

    Returns t (parameter) or None if parallel.
    The intersection point is ray_origin + t * ray_dir.
    """
    denom = np.dot(plane_normal, ray_dir)
    if abs(denom) < 1e-10:
        return None  # Ray is parallel to plane
    t = np.dot(plane_normal, plane_point - ray_origin) / denom
    return t

# Scenario: camera at (0, 0, 5) looking toward the origin
# Plane: z = 0 (the ground)
camera = np.array([0, 0, 5])
plane_point = np.array([0, 0, 0])
plane_normal = np.array([0, 0, 1])

# Several rays from the camera
print(f"\nCamera at {camera}, Ground plane: z = 0\n")

ray_directions = {
    "Straight down":    np.array([0, 0, -1]),
    "Angled forward":   np.array([1, 0, -1]) / np.sqrt(2),
    "Angled left":      np.array([-0.5, 1, -1]),
    "Parallel to ground": np.array([1, 0, 0]),
    "Upward":           np.array([0, 0, 1]),
}

for name, d in ray_directions.items():
    t = ray_plane_intersect(camera, d, plane_point, plane_normal)
    if t is None:
        print(f"  {name:22s} → No intersection (ray parallel to plane)")
    elif t < 0:
        print(f"  {name:22s} → t = {t:.2f} (behind camera, not visible)")
    else:
        hit = camera + t * d
        print(f"  {name:22s} → t = {t:.2f}, hit at ({hit[0]:.2f}, {hit[1]:.2f}, {hit[2]:.2f})")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 10: Application — Backface Culling                                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 10: Application — Backface Culling")
print("=" * 60)

print("""
In real-time 3D rendering, about half the triangles in a scene
face AWAY from the camera. Drawing them is wasted effort.

Test: if n̂ · V̂ < 0, the triangle faces away → skip it.
  n̂ = surface normal
  V̂ = direction from surface to camera
""")

camera_pos = np.array([0, 0, 10])

test_triangles = [
    ("Floor (faces up)",      np.array([0, 0, 1])),    # Normal points toward camera
    ("Ceiling (faces down)",  np.array([0, 0, -1])),   # Normal points away
    ("Wall (faces right)",    np.array([1, 0, 0])),     # Normal perpendicular to view
    ("Slope (faces camera)",  np.array([0.3, 0, 0.95])),
    ("Back wall (faces away)", np.array([0, 0.5, -0.87])),
]

surface_center = np.array([0, 0, 0])
view_dir = camera_pos - surface_center
view_dir = view_dir / np.linalg.norm(view_dir)

drawn = 0
culled = 0
print(f"\n  Camera at {camera_pos}, viewing from direction V̂ = {view_dir}\n")

for name, normal in test_triangles:
    d = np.dot(normal, view_dir)
    if d > 0:
        action = "DRAW"
        drawn += 1
        symbol = "✓"
    else:
        action = "CULL"
        culled += 1
        symbol = "✗"

    print(f"  {symbol} {name:30s}  n̂·V̂ = {d:6.2f}  → {action}")

print(f"\n  Result: Draw {drawn}, Cull {culled} → saved {culled/(drawn+culled)*100:.0f}% of rendering work!")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 11: 2D Cross Product (Bonus)                                       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 11: 2D Cross Product (Bonus)")
print("=" * 60)

print("""
The cross product is only defined in 3D, but there's a useful 2D analog.

For 2D vectors u = (a, b) and v = (c, d):
  "2D cross product" = ad - bc  (a scalar)

This gives the SIGNED AREA of the parallelogram.
  > 0 → v is counter-clockwise from u
  = 0 → u and v are parallel
  < 0 → v is clockwise from u

This is used in computational geometry for:
  • Determining if a point is left or right of a line
  • Polygon winding order (clockwise vs counter-clockwise)
  • Convex hull algorithms
""")

def cross_2d(u, v):
    """2D cross product: returns signed area scalar."""
    return u[0]*v[1] - u[1]*v[0]

pairs_2d = [
    ([1, 0], [0, 1],  "Standard basis"),
    ([1, 0], [1, 1],  "45° counter-clockwise"),
    ([1, 0], [1, -1], "45° clockwise"),
    ([2, 3], [4, 6],  "Parallel"),
]

print()
for u_list, v_list, desc in pairs_2d:
    u, v = np.array(u_list), np.array(v_list)
    c = cross_2d(u, v)
    orientation = "CCW" if c > 0 else ("CW" if c < 0 else "Parallel")
    print(f"  {desc:28s}  ({u[0]},{u[1]}) × ({v[0]},{v[1]}) = {c:5.1f}  → {orientation}")

# --- Visualization: 2D signed area ---
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

cases_2d = [
    {"u": [2, 1], "v": [-1, 2], "title": "Positive (CCW)"},
    {"u": [2, 1], "v": [4, 2], "title": "Zero (parallel)"},
    {"u": [2, 1], "v": [1, -2], "title": "Negative (CW)"},
]

for ax, case in zip(axes, cases_2d):
    u = np.array(case["u"])
    v = np.array(case["v"])
    c = cross_2d(u, v)

    ax.set_xlim(-4, 5)
    ax.set_ylim(-4, 4)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    # Parallelogram
    if abs(c) > 0.01:
        para = plt.Polygon([(0,0), u, u+v, v], alpha=0.15,
                           facecolor=GREEN if c > 0 else PINK, edgecolor='none')
        ax.add_patch(para)

    # Vectors
    ax.annotate('', xy=u, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=CYAN, lw=2.5))
    ax.annotate('', xy=v, xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=ORANGE, lw=2.5))

    ax.text(u[0]+0.15, u[1]+0.15, 'u', color=CYAN, fontsize=13, fontweight='bold')
    ax.text(v[0]+0.15, v[1]+0.15, 'v', color=ORANGE, fontsize=13, fontweight='bold')

    color = GREEN if c > 0 else (PINK if c < 0 else GOLD)
    ax.set_title(case["title"], fontsize=12, fontweight='bold')
    ax.text(0.5, 0.02, f"cross = {c:.0f}", transform=ax.transAxes,
            ha='center', fontsize=13, fontweight='bold', color=color)

plt.suptitle("2D Cross Product = Signed Area", fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig5_2d_cross_product.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig5_2d_cross_product.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS EXERCISES                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 4: Mesh Normal Computation
  A 3D model of a cube has the following front face defined by two triangles:
    Triangle 1: A=(0,0,0), B=(1,0,0), C=(1,1,0)
    Triangle 2: A=(0,0,0), C=(1,1,0), D=(0,1,0)

  Compute the surface normal for each triangle.
  Do they point in the same direction? Why does this matter for rendering?
""")
# YOUR CODE HERE

print("""
✏️ EXERCISE 5: Ray Tracing
  A camera is at position (2, 3, 10).
  A ray is cast in direction (-0.2, -0.3, -1) (toward the scene).
  The ground plane is z = 0.

  1. At what parameter t does the ray hit the ground?
  2. What are the (x, y) coordinates of the hit point?
  3. If the ground normal is (0, 0, 1), compute the Lambertian brightness
     with a light at direction L̂ = (0.5, 0.5, 0.707).

  Hint: Use ray_plane_intersect() and lambertian_brightness().
""")
# YOUR CODE HERE

print("""
✏️ EXERCISE 6: Coplanarity Test
  Four points: A=(1,0,0), B=(0,1,0), C=(0,0,1), D=(1,1,1).

  Are they coplanar?
  Method: compute the plane through A, B, C, then check if D is on that plane.

  Hint: Use plane_from_three_points() and point_on_plane().
""")
# YOUR CODE HERE


print("\n" + "=" * 60)
print("  Lab complete! Review the figures and check your exercises.")
print("=" * 60)
