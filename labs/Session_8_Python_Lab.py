"""
=============================================================================
 Session 8 — Python Lab: Systems of Equations & Gaussian Elimination
 Mathematics Foundations for Computer Science & AI
 Week 2, Session 8
=============================================================================

 Requirements: pip install numpy matplotlib sympy
=============================================================================
"""

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    'figure.facecolor': '#0f1117', 'axes.facecolor': '#0f1117',
    'axes.edgecolor': '#333', 'axes.labelcolor': '#e0e0e0',
    'text.color': '#e0e0e0', 'xtick.color': '#888', 'ytick.color': '#888',
    'grid.color': '#222', 'grid.alpha': 0.5, 'font.size': 11,
})

CYAN = '#00d4ff'; ORANGE = '#ff6b35'; GREEN = '#00e676'
PINK = '#ff4081'; GOLD = '#ffd740'; PURPLE = '#b388ff'


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 1: Building Systems in Matrix Form                                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Building Systems in Matrix Form")
print("=" * 60)

# System:  x + 2y = 5
#         3x +  y = 5

A = np.array([[1, 2],
              [3, 1]], dtype=float)
b = np.array([5, 5], dtype=float)

print(f"\nSystem:  x + 2y = 5")
print(f"        3x +  y = 5\n")
print(f"A =\n{A}\n")
print(f"b = {b}\n")

# Solve with NumPy
x = np.linalg.solve(A, b)
print(f"Solution (np.linalg.solve): x = {x[0]}, y = {x[1]}")
print(f"Verify: A @ x = {A @ x}  (should equal b = {b})")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Gaussian Elimination — Step by Step                             ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Gaussian Elimination — Step by Step")
print("=" * 60)

def print_augmented(M, step=""):
    """Pretty-print an augmented matrix."""
    rows, cols = M.shape
    n_vars = cols - 1
    if step:
        print(f"\n  {step}")
    for i in range(rows):
        row_str = "  │ "
        for j in range(cols):
            if j == n_vars:
                row_str += "│ "
            row_str += f"{M[i,j]:7.2f} "
        row_str += "│"
        print(row_str)

def gaussian_elimination(A, b, verbose=True):
    """Perform Gaussian elimination with partial pivoting.
    Returns the augmented matrix in REF.
    """
    n = len(b)
    # Build augmented matrix
    M = np.column_stack([A.copy().astype(float), b.copy().astype(float)])

    if verbose:
        print_augmented(M, "Initial augmented matrix:")

    for col in range(min(n, A.shape[1])):
        # Partial pivoting: find the largest entry in column
        max_row = col + np.argmax(np.abs(M[col:, col]))
        if abs(M[max_row, col]) < 1e-12:
            if verbose:
                print(f"\n  Column {col}: no pivot available, skip")
            continue

        # Swap if needed
        if max_row != col:
            M[[col, max_row]] = M[[max_row, col]]
            if verbose:
                print_augmented(M, f"R{col+1} ↔ R{max_row+1} (swap for larger pivot):")

        # Eliminate below
        for row in range(col + 1, n):
            if abs(M[row, col]) < 1e-12:
                continue
            factor = M[row, col] / M[col, col]
            M[row] = M[row] - factor * M[col]
            if verbose:
                print_augmented(M, f"R{row+1} ← R{row+1} - ({factor:.2f})·R{col+1}:")

    return M

# Example: 3×3 system
A = np.array([[2, 1, -1],
              [-3, -1, 2],
              [-2, 1, 2]], dtype=float)
b = np.array([8, -11, -3], dtype=float)

print(f"\nSystem:")
print(f"  2x +  y -  z =  8")
print(f" -3x -  y + 2z = -11")
print(f" -2x +  y + 2z = -3")

ref = gaussian_elimination(A, b)


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Back Substitution                                               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 3: Back Substitution")
print("=" * 60)

def back_substitute(M):
    """Solve from REF via back substitution."""
    n = M.shape[0]
    x = np.zeros(n)

    for i in range(n - 1, -1, -1):
        # Find pivot column
        pivot_col = -1
        for j in range(M.shape[1] - 1):
            if abs(M[i, j]) > 1e-12:
                pivot_col = j
                break

        if pivot_col == -1:
            continue  # all-zero row

        # x[pivot_col] = (b - sum of known terms) / pivot
        rhs = M[i, -1]
        for j in range(pivot_col + 1, M.shape[1] - 1):
            rhs -= M[i, j] * x[j]
        x[pivot_col] = rhs / M[i, pivot_col]

        print(f"  Row {i+1}: x{pivot_col+1} = ({M[i,-1]:.2f}"
              + "".join(f" - ({M[i,j]:.2f})({x[j]:.2f})" for j in range(pivot_col+1, M.shape[1]-1) if abs(M[i,j]) > 1e-12)
              + f") / {M[i,pivot_col]:.2f} = {x[pivot_col]:.2f}")

    return x

solution = back_substitute(ref)
print(f"\n  Solution: x = {solution}")

# Verify
print(f"\n  Verify A @ x = {A @ solution}")
print(f"  Original b   = {b}")
print(f"  Match: {np.allclose(A @ solution, b)} ✓")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: RREF (Reduced Row Echelon Form)                                ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 4: RREF")
print("=" * 60)

def rref(A, b, verbose=True):
    """Compute the Reduced Row Echelon Form."""
    n = len(b)
    M = np.column_stack([A.copy().astype(float), b.copy().astype(float)])

    if verbose:
        print_augmented(M, "Start:")

    pivots = []

    # Forward elimination
    row = 0
    for col in range(A.shape[1]):
        if row >= n:
            break
        # Find pivot
        max_row = row + np.argmax(np.abs(M[row:, col]))
        if abs(M[max_row, col]) < 1e-12:
            continue
        if max_row != row:
            M[[row, max_row]] = M[[max_row, row]]

        # Scale pivot to 1
        M[row] = M[row] / M[row, col]

        # Eliminate all other rows (above AND below)
        for i in range(n):
            if i != row and abs(M[i, col]) > 1e-12:
                M[i] = M[i] - M[i, col] * M[row]

        pivots.append(col)
        row += 1

    if verbose:
        print_augmented(M, "RREF:")
        print(f"\n  Pivot columns: {pivots}")
        print(f"  Rank: {len(pivots)}")

    return M, pivots

A = np.array([[2, 1, -1],
              [-3, -1, 2],
              [-2, 1, 2]], dtype=float)
b = np.array([8, -11, -3], dtype=float)

M_rref, pivots = rref(A, b)

print(f"\n  Solution read directly from RREF:")
for i, col in enumerate(pivots):
    print(f"    x{col+1} = {M_rref[i, -1]:.2f}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: Visualizing 2D Systems                                          ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 5: Visualizing 2D Systems")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(17, 5.5))
x_range = np.linspace(-2, 6, 300)

cases = [
    {
        "title": "Unique Solution\n(lines intersect)",
        "eqs": [
            (1, 2, 5, "x + 2y = 5"),    # ax + by = c
            (3, 1, 5, "3x + y = 5"),
        ],
        "color": GREEN,
    },
    {
        "title": "No Solution\n(parallel lines)",
        "eqs": [
            (1, 1, 2, "x + y = 2"),
            (1, 1, 5, "x + y = 5"),
        ],
        "color": PINK,
    },
    {
        "title": "Infinite Solutions\n(same line)",
        "eqs": [
            (1, 1, 2, "x + y = 2"),
            (2, 2, 4, "2x + 2y = 4"),
        ],
        "color": GOLD,
    },
]

for ax, case in zip(axes, cases):
    ax.set_xlim(-2, 6)
    ax.set_ylim(-2, 6)
    ax.set_aspect('equal')
    ax.grid(True, linewidth=0.3)
    ax.axhline(0, color='#444', linewidth=0.5)
    ax.axvline(0, color='#444', linewidth=0.5)

    colors_line = [CYAN, ORANGE]
    for (a, b, c, label), lc in zip(case["eqs"], colors_line):
        if abs(b) > 1e-10:
            y = (c - a * x_range) / b
            ax.plot(x_range, y, color=lc, linewidth=2, label=label)
        else:
            ax.axvline(c / a, color=lc, linewidth=2, label=label)

    # Mark intersection if unique
    if case["color"] == GREEN:
        A_sys = np.array([[case["eqs"][0][0], case["eqs"][0][1]],
                          [case["eqs"][1][0], case["eqs"][1][1]]])
        b_sys = np.array([case["eqs"][0][2], case["eqs"][1][2]])
        try:
            sol = np.linalg.solve(A_sys, b_sys)
            ax.plot(sol[0], sol[1], 'o', color=GREEN, markersize=12, zorder=5)
            ax.text(sol[0]+0.2, sol[1]+0.3, f'({sol[0]:.0f}, {sol[1]:.0f})',
                    color=GREEN, fontsize=12, fontweight='bold')
        except np.linalg.LinAlgError:
            pass

    ax.legend(facecolor='#1a1a2e', edgecolor='#333', labelcolor='#e0e0e0', fontsize=9, loc='upper right')
    ax.set_title(case["title"], fontsize=12, fontweight='bold', color=case["color"])

plt.suptitle("Three Types of Linear Systems in 2D",
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig("fig1_system_types.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_system_types.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: Solution Type Classification                                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 6: Classifying Solution Types")
print("=" * 60)

def classify_system(A, b):
    """Classify a linear system as unique, infinite, or inconsistent."""
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    m, n = A.shape

    rank_A = np.linalg.matrix_rank(A)
    augmented = np.column_stack([A, b])
    rank_aug = np.linalg.matrix_rank(augmented)

    if rank_aug > rank_A:
        return "NO SOLUTION", rank_A, rank_aug
    elif rank_A == n:
        return "UNIQUE SOLUTION", rank_A, rank_aug
    else:
        free_vars = n - rank_A
        return f"INFINITE SOLUTIONS ({free_vars} free variable{'s' if free_vars > 1 else ''})", rank_A, rank_aug

systems = [
    ("x+2y=5, 3x+y=5",           [[1,2],[3,1]],         [5,5]),
    ("x+y=2, 2x+2y=5 (parallel)", [[1,1],[2,2]],         [2,5]),
    ("x+y=2, 2x+2y=4 (same)",     [[1,1],[2,2]],         [2,4]),
    ("x+y+z=6, 2x-y+z=3",         [[1,1,1],[2,-1,1]],    [6,3]),
    ("3×3 full rank",              [[1,0,0],[0,1,0],[0,0,1]], [1,2,3]),
    ("3×3 rank deficient",         [[1,2,3],[2,4,6],[0,1,1]], [6,12,3]),
]

print()
for name, A, b in systems:
    result, rA, rAb = classify_system(A, b)
    print(f"  {name:35s}  rank(A)={rA} rank([A|b])={rAb} → {result}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: Rank and Pivots                                                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 7: Rank = Number of Pivots")
print("=" * 60)

matrices = [
    ("Full rank 3×3", np.array([[1,0,0],[0,1,0],[0,0,1]])),
    ("Rank 2 (row3 = row1+row2)", np.array([[1,2,3],[4,5,6],[5,7,9]])),
    ("Rank 1 (all rows parallel)", np.array([[1,2,3],[2,4,6],[3,6,9]])),
    ("Rank 2 (3×4)", np.array([[1,2,0,1],[0,0,1,2],[1,2,1,3]])),
]

print()
for name, M in matrices:
    rank = np.linalg.matrix_rank(M)
    print(f"  {name:35s}  shape={M.shape}  rank={rank}")

    # Show RREF to see pivots
    m, n = M.shape
    R = M.astype(float).copy()
    pivots = []
    row = 0
    for col in range(n):
        if row >= m:
            break
        max_r = row + np.argmax(np.abs(R[row:, col]))
        if abs(R[max_r, col]) < 1e-12:
            continue
        R[[row, max_r]] = R[[max_r, row]]
        R[row] = R[row] / R[row, col]
        for i in range(m):
            if i != row and abs(R[i, col]) > 1e-12:
                R[i] -= R[i, col] * R[row]
        pivots.append(col)
        row += 1

    print(f"    Pivot columns: {pivots}  ({len(pivots)} pivots = rank)")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: Practical Application — Fitting a Line                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 8: Application — Fitting a Line Through Points")
print("=" * 60)

print("""
Given 3 data points, find the line y = mx + c that best fits them.

If we have exactly 2 points, the system is exactly determined (unique solution).
If we have 3+ points, the system is overdetermined (use least squares).
""")

# 2 points: exact solution
points_2 = np.array([[1, 2], [3, 6]])
print(f"  Two points: {points_2.tolist()}")

A_2 = np.column_stack([points_2[:, 0], np.ones(2)])  # [[x1, 1], [x2, 1]]
b_2 = points_2[:, 1]
params_2 = np.linalg.solve(A_2, b_2)
print(f"  Exact fit: y = {params_2[0]:.1f}x + {params_2[1]:.1f}")

# 3 points: overdetermined
points_3 = np.array([[1, 2.1], [2, 3.9], [3, 6.2]])
print(f"\n  Three points: {points_3.tolist()}")

A_3 = np.column_stack([points_3[:, 0], np.ones(3)])
b_3 = points_3[:, 1]

# Normal equation: (A^T A) w = A^T b
ATA = A_3.T @ A_3
ATb = A_3.T @ b_3
params_3 = np.linalg.solve(ATA, ATb)
print(f"  Least squares fit: y = {params_3[0]:.2f}x + {params_3[1]:.2f}")

# Also using NumPy's lstsq
params_ls, residuals, _, _ = np.linalg.lstsq(A_3, b_3, rcond=None)
print(f"  np.linalg.lstsq:  y = {params_ls[0]:.2f}x + {params_ls[1]:.2f}")

# Visualization
fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(points_3[:, 0], points_3[:, 1], c=CYAN, s=80, zorder=5, label='Data points')

x_fit = np.linspace(0, 4, 100)
y_fit = params_3[0] * x_fit + params_3[1]
ax.plot(x_fit, y_fit, color=ORANGE, linewidth=2, label=f'Least squares: y = {params_3[0]:.2f}x + {params_3[1]:.2f}')

ax.set_xlabel('x', fontsize=12)
ax.set_ylabel('y', fontsize=12)
ax.set_title("Line Fitting = Solving an Overdetermined System", fontsize=13, fontweight='bold')
ax.legend(facecolor='#1a1a2e', edgecolor='#333', labelcolor='#e0e0e0')
ax.grid(True, linewidth=0.3)

plt.tight_layout()
plt.savefig("fig2_line_fitting.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_line_fitting.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 9: Singular Systems — When Things Break                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 9: Singular Systems")
print("=" * 60)

# Singular matrix: det = 0
W = np.array([[1, 2], [3, 6]], dtype=float)
print(f"\n  W =\n{W}")
print(f"  det(W) = {np.linalg.det(W):.1f}  (singular!)")
print(f"  rank(W) = {np.linalg.matrix_rank(W)}")

# Try to solve W @ x = [5, 15]
b1 = np.array([5.0, 15.0])
print(f"\n  System W @ x = {b1}")
print(f"  Note: b = 3 × first column of W → consistent (infinite solutions)")

# RREF
M_rref1, pivots1 = rref(W, b1, verbose=False)
print(f"  RREF:\n  {np.round(M_rref1, 4)}")
print(f"  Pivots: {pivots1}")
print(f"  Free variable: x2. Solution: x1 = 5 - 2*x2, x2 = anything")

# Try inconsistent case
b2 = np.array([5.0, 16.0])
print(f"\n  System W @ x = {b2}")
M_rref2, pivots2 = rref(W, b2, verbose=False)
print(f"  RREF:\n  {np.round(M_rref2, 4)}")
last_row = M_rref2[-1]
if np.allclose(last_row[:-1], 0) and abs(last_row[-1]) > 1e-10:
    print(f"  Row [0, 0 | {last_row[-1]:.1f}] → 0 = {last_row[-1]:.1f} → NO SOLUTION")

print("""
  Key insight for ML: if a weight matrix is singular (rank-deficient),
  the system W @ x = y doesn't have a unique solution.
  • This happens when neurons are redundant (one is a multiple of another).
  • The network has "wasted" capacity.
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 10: NumPy vs Manual — When to Use What                            ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 10: NumPy Solver Reference")
print("=" * 60)

print("""
  In practice, you'll use NumPy. But understanding the algorithm
  lets you diagnose failures and choose the right tool.

  TOOL                        USE WHEN
  ─────────────────────────   ─────────────────────────────────
  np.linalg.solve(A, b)      A is square and invertible
  np.linalg.lstsq(A, b)      A is rectangular (over/underdetermined)
  np.linalg.inv(A) @ b       Never (slower and less stable than solve)
  np.linalg.matrix_rank(A)   Check if unique solution exists
  scipy.linalg.lu(A)         Need the factorization (LU decomposition)
""")

# Demo: what happens when you call solve on a singular matrix
print("  Calling np.linalg.solve on a singular matrix:")
try:
    bad = np.linalg.solve(W, b2)
    print(f"  Result: {bad}  (WRONG — NumPy didn't catch it!)")
except np.linalg.LinAlgError as e:
    print(f"  Error: {e}  ← NumPy correctly refuses")

print("\n  Better: check rank first, then use lstsq for safety.")
rank = np.linalg.matrix_rank(W)
n_unknowns = W.shape[1]
print(f"  rank(W) = {rank}, unknowns = {n_unknowns}")
if rank < n_unknowns:
    print(f"  → System is rank-deficient. Use lstsq for a minimum-norm solution.")
    x_ls, res, _, _ = np.linalg.lstsq(W, b1, rcond=None)
    print(f"  lstsq solution: {x_ls}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS EXERCISES                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 1: Manual Gaussian Elimination
  Solve by hand (then verify with NumPy):
    x + y + z = 6
    2x - y + z = 3
    x + 3y - z = 2
  Write the augmented matrix, perform elimination, back-substitute.

✏️ EXERCISE 2: Classify These Systems
  a) 2x + 3y = 1, 4x + 6y = 2
  b) 2x + 3y = 1, 4x + 6y = 5
  c) x + y + z = 1, x - y + z = 0, 2x + z = 1
  Use classify_system() to check your answers.

✏️ EXERCISE 3: Fit a Parabola
  Fit y = ax² + bx + c through: (1, 2), (2, 3), (3, 6).
  Set up the 3×3 system and solve it.
  Hint: A = [[1, 1, 1], [4, 2, 1], [9, 3, 1]], b = [2, 3, 6]

✏️ EXERCISE 4: Network Diagnosis
  A neural network has W = [[1, 2, 3], [2, 4, 6], [1, 1, 1]].
  What is the rank of W? How many truly independent neurons are there?
  If you wanted all 3 neurons to be independent, suggest a fix.
""")

print("\n" + "=" * 60)
print("  Lab complete! Gaussian elimination is the workhorse")
print("  algorithm of linear algebra. Everything builds on this.")
print("=" * 60)
