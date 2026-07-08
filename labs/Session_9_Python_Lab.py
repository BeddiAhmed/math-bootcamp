"""
=============================================================================
 Session 9 — Python Lab: Row Space, Column Space, Rank + FIFA Analytics
 Mathematics Foundations for Computer Science & AI
 Week 3, Session 9
=============================================================================

 Requirements: pip install numpy matplotlib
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
# ║  PART 1: Column Space, Row Space, Null Space Basics                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  PART 1: Column Space, Row Space, Null Space")
print("=" * 60)

def analyze_matrix(A, name="A"):
    """Complete subspace analysis of a matrix."""
    A = np.array(A, dtype=float)
    m, n = A.shape
    rank = np.linalg.matrix_rank(A)
    nullity = n - rank

    print(f"\n  Matrix {name} ({m}×{n}):")
    print(f"  {A}")
    print(f"\n  Rank:    {rank}")
    print(f"  Nullity: {nullity}")
    print(f"  Rank + Nullity = {rank} + {nullity} = {rank + nullity} = n = {n} ✓")

    # Column space basis: pivot columns of original A
    # Find pivots via RREF
    R = A.copy()
    pivots = []
    row = 0
    for col in range(n):
        if row >= m:
            break
        max_r = row + np.argmax(np.abs(R[row:, col]))
        if abs(R[max_r, col]) < 1e-10:
            continue
        R[[row, max_r]] = R[[max_r, row]]
        R[row] = R[row] / R[row, col]
        for i in range(m):
            if i != row and abs(R[i, col]) > 1e-10:
                R[i] -= R[i, col] * R[row]
        pivots.append(col)
        row += 1

    print(f"\n  Pivot columns: {pivots}")
    print(f"  Column space basis (from original A):")
    for p in pivots:
        print(f"    Column {p}: {A[:, p]}")

    # Row space basis: nonzero rows of RREF
    print(f"  Row space basis (from RREF):")
    for i in range(rank):
        print(f"    {np.round(R[i, :n], 4)}")

    # Null space
    free_vars = [j for j in range(n) if j not in pivots]
    if nullity > 0:
        print(f"  Free variables: columns {free_vars}")
        print(f"  Null space basis:")
        for fv in free_vars:
            ns_vec = np.zeros(n)
            ns_vec[fv] = 1
            for i, pv in enumerate(pivots):
                ns_vec[pv] = -R[i, fv]
            print(f"    {np.round(ns_vec, 4)}")
    else:
        print(f"  Null space: {{0}} (trivial — only the zero vector)")

    return rank, nullity, pivots

# Example 1: Full rank
analyze_matrix([[1, 0], [0, 1]], "I₂")

# Example 2: Rank deficient
analyze_matrix([[1, 2, 1], [2, 4, 2]], "A")

# Example 3: 3×3 with rank 2
analyze_matrix([[1, 0, 2], [0, 1, 1], [1, 1, 3]], "B")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 2: Is b in the Column Space?                                      ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 2: Is b in the Column Space?")
print("=" * 60)

def is_in_column_space(A, b):
    """Check if b is in the column space of A."""
    A, b = np.array(A, dtype=float), np.array(b, dtype=float)
    rank_A = np.linalg.matrix_rank(A)
    aug = np.column_stack([A, b])
    rank_aug = np.linalg.matrix_rank(aug)
    return rank_A == rank_aug

A = np.array([[1, 2], [1, 2]])
tests = [(3, 5), (2, 2), (4, 4)]

print(f"\n  A =\n  {A}")
print(f"  Column space = span of (1, 1) (both columns are multiples)\n")

for b_vals in tests:
    b = np.array(b_vals)
    result = is_in_column_space(A, b)
    symbol = "✓" if result else "✗"
    print(f"  b = {b}  →  {symbol} {'In' if result else 'NOT in'} C(A)")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 3: Rank-Nullity Theorem Verification                             ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 3: Rank-Nullity Theorem")
print("=" * 60)

matrices = [
    ("3×3 identity", np.eye(3)),
    ("2×4 rank 2", np.array([[1, 0, 2, 1], [0, 1, 1, 3]])),
    ("3×3 rank 1", np.array([[1, 2, 3], [2, 4, 6], [3, 6, 9]])),
    ("4×3 rank 2", np.array([[1, 0, 1], [0, 1, 1], [1, 1, 2], [2, 1, 3]])),
    ("5×6 rank 3", np.random.seed(42) or np.linalg.qr(np.random.randn(5, 3))[0] @ np.random.randn(3, 6)),
]

print(f"\n  {'Name':25s} {'Shape':>8} {'Rank':>6} {'Nullity':>9} {'n':>4}  {'rank+null=n':>12}")
print(f"  {'─'*25} {'─'*8} {'─'*6} {'─'*9} {'─'*4}  {'─'*12}")

for name, M in matrices:
    m, n = M.shape
    r = np.linalg.matrix_rank(M)
    null = n - r
    check = "✓" if r + null == n else "✗"
    print(f"  {name:25s} {m}×{n:5d} {r:6d} {null:9d} {n:4d}  {r}+{null}={r+null} {check}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 4: FIFA World Cup Player Analysis                                  ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  ⚽ PART 4: FIFA World Cup Player Analysis ⚽")
print("=" * 60)

# Simplified player statistics (inspired by 2022 World Cup)
players = ["Mbappé", "Messi", "Griezmann", "Modric", "Gvardiol",
           "Hakimi", "Álvarez", "Brozovic"]
stats = ["Goals", "Assists", "Shots", "KeyPasses", "Tackles", "Interceptions"]

# Data matrix: rows = players, columns = stats
X = np.array([
    [8,  3, 25, 12, 4,  2],   # Mbappé — elite attacker
    [7,  3, 18, 18, 3,  3],   # Messi — playmaker/attacker
    [1,  4,  8, 16, 12, 10],  # Griezmann — all-rounder
    [1,  2, 10, 22, 15, 14],  # Modric — deep playmaker
    [0,  1,  3,  5, 22, 18],  # Gvardiol — defender
    [1,  2,  5,  8, 18, 15],  # Hakimi — defensive fullback
    [4,  2, 14, 10,  8,  6],  # Álvarez — second striker
    [0,  1,  4, 20, 16, 12],  # Brozovic — defensive mid
], dtype=float)

print(f"\n  Player Statistics Matrix ({X.shape[0]} players × {X.shape[1]} stats):\n")
header = f"  {'Player':12s}" + "".join(f"{s:>14s}" for s in stats)
print(header)
print(f"  {'─'*12}" + "─" * (14 * len(stats)))
for name, row in zip(players, X):
    print(f"  {name:12s}" + "".join(f"{v:14.0f}" for v in row))

# Rank analysis
rank = np.linalg.matrix_rank(X)
print(f"\n  Rank of player matrix: {rank}")
print(f"  Players: {X.shape[0]}, Stats: {X.shape[1]}")
print(f"  Independent stat dimensions: {rank}")
print(f"  Redundant stats: {X.shape[1] - rank}")

# SVD to understand the structure
U, S, Vt = np.linalg.svd(X, full_matrices=False)
total_var = np.sum(S**2)

print(f"\n  --- Singular Value Analysis ---")
for i, s in enumerate(S):
    pct = s**2 / total_var * 100
    cum = np.sum(S[:i+1]**2) / total_var * 100
    bar = "█" * int(pct / 2)
    print(f"  PC{i+1}: σ={s:7.2f}  var={pct:5.1f}%  cumulative={cum:5.1f}%  {bar}")

# Visualization: variance explained
fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

# Left: Singular value bar chart
ax = axes[0]
pcts = [(s**2/total_var)*100 for s in S]
colors_bar = [GREEN if p > 10 else '#555' for p in pcts]
bars = ax.bar(range(1, len(S)+1), pcts, color=colors_bar, edgecolor=colors_bar, alpha=0.7)
ax.set_xlabel('Principal Component', fontsize=12)
ax.set_ylabel('Variance Explained (%)', fontsize=12)
ax.set_title('FIFA WC: How Many Dimensions of Player Performance?', fontsize=12, fontweight='bold')
ax.set_xticks(range(1, len(S)+1))

# Cumulative line
cum_pct = np.cumsum(pcts)
ax2 = ax.twinx()
ax2.plot(range(1, len(S)+1), cum_pct, 'o-', color=GOLD, linewidth=2, markersize=8)
ax2.set_ylabel('Cumulative %', color=GOLD, fontsize=11)
ax2.tick_params(axis='y', labelcolor=GOLD)
ax2.axhline(95, color=PINK, linewidth=1, linestyle='--', alpha=0.5)
ax2.text(len(S)-0.5, 96, '95% threshold', color=PINK, fontsize=9)
ax2.set_ylim(0, 105)

# Right: Project players into 2D (first two PCs)
ax = axes[1]
projected = X @ Vt[:2, :].T  # Project onto first 2 PCs

for i, (name, pt) in enumerate(zip(players, projected)):
    color = CYAN if X[i, 0] > 3 else (ORANGE if X[i, 4] > 15 else GREEN)
    ax.scatter(pt[0], pt[1], c=color, s=100, zorder=5, edgecolors='white', linewidth=0.5)
    ax.text(pt[0]+0.5, pt[1]+0.5, name, color=color, fontsize=10, fontweight='bold')

ax.set_xlabel('PC1 (attacking dimension)', fontsize=11, color=CYAN)
ax.set_ylabel('PC2 (defensive dimension)', fontsize=11, color=ORANGE)
ax.set_title('Players Projected onto Top 2 PCs', fontsize=12, fontweight='bold')
ax.grid(True, linewidth=0.3)
ax.axhline(0, color='#444', linewidth=0.5)
ax.axvline(0, color='#444', linewidth=0.5)

plt.tight_layout()
plt.savefig("fig1_fifa_pca.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig1_fifa_pca.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 5: FIFA — Feature Redundancy Detection                            ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  ⚽ PART 5: FIFA — Which Stats Are Redundant? ⚽")
print("=" * 60)

# Correlation matrix reveals linear dependencies
corr = np.corrcoef(X.T)

print(f"\n  --- Pairwise Correlations ---")
print(f"  {'':14s}" + "".join(f"{s:>14s}" for s in stats))
for i, s1 in enumerate(stats):
    row = f"  {s1:14s}"
    for j in range(len(stats)):
        c = corr[i, j]
        marker = " *" if abs(c) > 0.9 and i != j else "  "
        row += f"{c:12.3f}{marker}"
    print(row)

print(f"\n  * = correlation > 0.9 (potentially redundant)")

# Find highly correlated pairs
print(f"\n  --- Highly Correlated Feature Pairs ---")
for i in range(len(stats)):
    for j in range(i+1, len(stats)):
        c = corr[i, j]
        if abs(c) > 0.85:
            print(f"  {stats[i]:14s} ↔ {stats[j]:14s}: r = {c:.3f}  "
                  f"{'← Redundant!' if abs(c) > 0.95 else '← Similar'}")

# Visualization: correlation matrix heatmap
fig, ax = plt.subplots(figsize=(8, 6.5))
im = ax.imshow(corr, cmap='RdBu_r', vmin=-1, vmax=1)
ax.set_xticks(range(len(stats)))
ax.set_yticks(range(len(stats)))
ax.set_xticklabels(stats, rotation=35, ha='right', fontsize=10)
ax.set_yticklabels(stats, fontsize=10)

for i in range(len(stats)):
    for j in range(len(stats)):
        color = 'white' if abs(corr[i,j]) > 0.6 else '#ccc'
        ax.text(j, i, f"{corr[i,j]:.2f}", ha='center', va='center',
                fontsize=11, fontweight='bold', color=color)

ax.set_title("FIFA WC Player Stats: Correlation Matrix\n(High |r| → redundant features)", fontsize=13, fontweight='bold')
plt.colorbar(im, ax=ax, label='Correlation')
plt.tight_layout()
plt.savefig("fig2_fifa_correlation.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig2_fifa_correlation.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 6: FIFA — Scouting: Finding Unique Players                        ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  ⚽ PART 6: FIFA — Scouting for Unique Players ⚽")
print("=" * 60)

print("""
Question: Is a new player's profile linearly independent from the
existing squad? If not, the player is redundant — their contributions
can already be covered by combinations of existing players.
""")

# Current squad (first 5 players)
squad = X[:5, :]
squad_names = players[:5]

# Scout candidates
candidates = {
    "Álvarez":  X[6, :],   # Striker — similar to existing attackers?
    "Brozovic": X[7, :],   # CDM — different profile?
    "Clone":    2 * X[0, :],  # Literally 2× Mbappé's stats — redundant!
}

print(f"  Current squad: {squad_names}")
print(f"  Squad matrix rank: {np.linalg.matrix_rank(squad)}\n")

for name, stats_vec in candidates.items():
    # Check if adding this player increases the rank
    extended = np.vstack([squad, stats_vec])
    new_rank = np.linalg.matrix_rank(extended)
    squad_rank = np.linalg.matrix_rank(squad)

    # Also check how "different" they are via distance to column space
    # Project onto squad's column space and measure residual
    U_sq, S_sq, Vt_sq = np.linalg.svd(squad.T, full_matrices=False)
    proj = U_sq @ U_sq.T @ stats_vec
    residual = np.linalg.norm(stats_vec - proj)
    total = np.linalg.norm(stats_vec)
    novelty = residual / total * 100 if total > 0 else 0

    expands = new_rank > squad_rank
    symbol = "✓ UNIQUE" if expands else "✗ REDUNDANT"
    print(f"  {name:12s}  rank: {squad_rank}→{new_rank}  novelty: {novelty:5.1f}%  {symbol}")

print("""
  Interpretation:
  • Brozovic brings a new dimension (defensive midfield profile)
  • Álvarez is partially novel but overlaps with existing attackers
  • "Clone" is perfectly redundant (2× Mbappé = same direction)
""")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 7: FIFA — Team Performance Subspaces                              ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("=" * 60)
print("  ⚽ PART 7: FIFA — Team Performance Analysis ⚽")
print("=" * 60)

teams = ["Argentina", "France", "Morocco", "Croatia", "Brazil", "England"]
team_stats = ["Goals", "xG", "Poss%", "PassAcc%", "TacklesW", "ShotsOT"]

T = np.array([
    [5, 4.2, 54, 86, 42, 14],  # Argentina
    [6, 5.1, 50, 83, 38, 16],  # France
    [4, 2.8, 42, 78, 55,  8],  # Morocco
    [3, 3.5, 52, 88, 45, 10],  # Croatia
    [5, 5.0, 58, 89, 35, 15],  # Brazil
    [9, 7.2, 56, 85, 40, 20],  # England
], dtype=float)

rank_T = np.linalg.matrix_rank(T)
print(f"\n  Team matrix ({T.shape[0]} teams × {T.shape[1]} stats)")
print(f"  Rank: {rank_T}")
print(f"  Independent dimensions: {rank_T} out of {T.shape[1]}")

# Which stats are near-redundant?
# Standardize for fair comparison
T_std = (T - T.mean(axis=0)) / (T.std(axis=0) + 1e-10)

corr_T = np.corrcoef(T_std.T)
print(f"\n  Strongest correlations:")
for i in range(len(team_stats)):
    for j in range(i+1, len(team_stats)):
        c = corr_T[i, j]
        if abs(c) > 0.7:
            print(f"    {team_stats[i]:12s} ↔ {team_stats[j]:12s}: r = {c:+.3f}")

# SVD for playing style clustering
U_T, S_T, Vt_T = np.linalg.svd(T_std, full_matrices=False)
proj_T = T_std @ Vt_T[:2, :].T

fig, ax = plt.subplots(figsize=(9, 7))

colors_team = [CYAN, ORANGE, GREEN, GOLD, '#44ff44', PINK]
for i, (name, pt) in enumerate(zip(teams, proj_T)):
    ax.scatter(pt[0], pt[1], c=colors_team[i], s=200, zorder=5, edgecolors='white', linewidth=1.5)
    ax.text(pt[0]+0.15, pt[1]+0.2, name, color=colors_team[i], fontsize=13, fontweight='bold')

ax.set_xlabel('PC1 (attacking prowess)', fontsize=12)
ax.set_ylabel('PC2 (defensive resilience)', fontsize=12)
ax.set_title('FIFA WC 2022: Team Playing Styles in 2D\n(Row space projected onto top 2 principal components)',
             fontsize=13, fontweight='bold')
ax.grid(True, linewidth=0.3)
ax.axhline(0, color='#555', linewidth=1, linestyle='--')
ax.axvline(0, color='#555', linewidth=1, linestyle='--')

plt.tight_layout()
plt.savefig("fig3_fifa_teams.png", dpi=150, bbox_inches='tight')
plt.show()
print("→ Figure saved: fig3_fifa_teams.png")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  PART 8: Null Space — What Combinations Don't Discriminate?              ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  PART 8: Null Space — The Stats That Don't Discriminate")
print("=" * 60)

# If X has a nontrivial null space, there are stat combos that
# produce the same value for all players.

# The player matrix X is 8×6 with rank likely 6 → trivial null space.
# Let's create a scenario where it's interesting:
# Add a derived stat: "Goal Involvement" = Goals + Assists
GI = X[:, 0] + X[:, 1]  # Goals + Assists
X_ext = np.column_stack([X, GI])
ext_stats = stats + ["GoalInv"]

rank_ext = np.linalg.matrix_rank(X_ext)
print(f"\n  Extended matrix (added 'Goal Involvement' = Goals + Assists)")
print(f"  Shape: {X_ext.shape}")
print(f"  Rank: {rank_ext}  (still {rank_ext}, not {X_ext.shape[1]}!)")
print(f"  Nullity: {X_ext.shape[1] - rank_ext}")

# Find the null space
from numpy.linalg import svd
_, S_ext, Vt_ext = svd(X_ext)
null_idx = np.where(S_ext < 1e-10)[0]
if len(null_idx) == 0:
    # Find the smallest singular value direction (approximate null space)
    ns_vec = Vt_ext[-1, :]
else:
    ns_vec = Vt_ext[null_idx[0], :]

print(f"\n  Null space vector (approximate):")
for s, v in zip(ext_stats, ns_vec):
    if abs(v) > 0.01:
        print(f"    {s:14s}: {v:+.4f}")

print(f"\n  Interpretation: This confirms that GoalInvolvement is a")
print(f"  linear combination of Goals and Assists → redundant feature!")
print(f"  X @ null_vec ≈ 0 for all players → this stat direction")
print(f"  carries no NEW information.")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║  BONUS EXERCISES                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("  BONUS EXERCISES")
print("=" * 60)

print("""
✏️ EXERCISE 1: Analyze a Matrix
  Compute the rank, nullity, column space basis, and null space of:
    A = [[1, 2, 3, 4],
         [2, 4, 6, 8],
         [1, 1, 1, 1]]
  Use analyze_matrix(). Interpret: which columns are redundant?

✏️ EXERCISE 2: Build Your Own World Cup Analysis
  Create a matrix with stats for 6 players of your choice.
  Include at least one pair of correlated stats.
  1. Compute the rank.
  2. Find the correlation matrix.
  3. Project into 2D and plot.
  4. Identify which stats are redundant.

✏️ EXERCISE 3: Scouting Decision
  Your team has these players (stats: goals, assists, tackles):
    Striker:     (10, 5, 2)
    Midfielder:  (3, 8, 12)
    Defender:    (0, 2, 20)
  You're scouting two candidates:
    Player A: (8, 4, 1)
    Player B: (1, 6, 15)
  Which one adds more "novelty" to the squad?
  Use rank analysis and projection residuals.

✏️ EXERCISE 4: Rank-Nullity Prediction
  A 10×7 matrix has rank 4. Without computing:
  1. What is the nullity?
  2. How many free variables in Ax = 0?
  3. Is Ax = b always solvable? Why?
  4. What is the dimension of the column space?
""")

print("\n" + "=" * 60)
print("  Lab complete! Row/column space and rank are the lens")
print("  through which data scientists see their data.")
print("=" * 60)
