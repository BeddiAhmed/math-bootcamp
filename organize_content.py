#!/usr/bin/env python3
"""
organize_content.py — Organize session materials into the MkDocs site structure.

Run this after placing your raw session files in the content/ directory.
It copies markdown files into the docs/ tree and notebooks into notebooks/.

Usage:
    python organize_content.py
"""

import os
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"
NOTEBOOKS = ROOT / "notebooks"
LABS = ROOT / "labs"
TOOLS = ROOT / "tools"
CONTENT = ROOT / "content"  # put raw session files here

# Session mapping: session number → (week, week_dir, title)
SESSIONS = {
    1:  (1, "week1", "Vectors & Geometry"),
    2:  (1, "week1", "Dot Product & Similarity"),
    3:  (1, "week1", "Cross Product, Lines & Planes"),
    4:  (1, "week1", "Norms, NumPy & Review Quiz #1"),
    5:  (2, "week2", "Linear Combinations, Span & Independence"),
    6:  (2, "week2", "Basis, Dimension & Change of Basis"),
    7:  (2, "week2", "Matrix Fundamentals & Multiplication"),
    8:  (2, "week2", "Gaussian Elimination & Review Quiz #2"),
    9:  (3, "week3", "Row/Column Space, Rank & FIFA Analytics"),
    10: (3, "week3", "Linear Transformations"),
    11: (3, "week3", "Determinants & Invertibility"),
    12: (3, "week3", "Least Squares & Linear Regression"),
    13: (4, "week4", "Eigenvalues & Eigenvectors"),
    14: (4, "week4", "PCA & Dimensionality Reduction"),
    15: (4, "week4", "Functions of Several Variables"),
    16: (4, "week4", "Partial Derivatives"),
    17: (5, "week5", "Chain Rule & Backpropagation"),
    18: (5, "week5", "Gradients & Steepest Ascent"),
    19: (5, "week5", "Tangent Planes & Linear Approximation"),
    20: (5, "week5", "Critical Points & Review Quiz #3"),
    21: (6, "week6", "Lagrange Multipliers"),
    22: (6, "week6", "Gradient Descent"),
    23: (6, "week6", "Neural Networks"),
    24: (6, "week6", "Capstone & Review"),
}


def ensure_dirs():
    """Create all necessary directories."""
    for week in ["week1", "week2", "week3", "week4", "week5", "week6"]:
        (DOCS / week).mkdir(parents=True, exist_ok=True)
    (DOCS / "resources").mkdir(parents=True, exist_ok=True)
    NOTEBOOKS.mkdir(exist_ok=True)
    LABS.mkdir(exist_ok=True)
    TOOLS.mkdir(exist_ok=True)
    CONTENT.mkdir(exist_ok=True)


def copy_content():
    """Copy content files from content/ into the site structure."""
    if not CONTENT.exists():
        print(f"  No content/ directory found. Create it and add your session files.")
        return

    for f in sorted(CONTENT.iterdir()):
        name = f.name
        
        # Markdown lecture notes → docs/weekN/sessionNN.md
        if name.endswith('.md') and 'Session_' in name:
            # Extract session number
            try:
                num = int(name.split('Session_')[1].split('_')[0])
            except (ValueError, IndexError):
                print(f"  Skipping {name} (can't parse session number)")
                continue
            
            if num in SESSIONS:
                week_num, week_dir, title = SESSIONS[num]
                dest = DOCS / week_dir / f"session{num:02d}.md"
                shutil.copy2(f, dest)
                print(f"  📝 {name} → {dest.relative_to(ROOT)}")
        
        # Jupyter notebooks → notebooks/
        elif name.endswith('.ipynb'):
            dest = NOTEBOOKS / name
            shutil.copy2(f, dest)
            print(f"  💻 {name} → {dest.relative_to(ROOT)}")
        
        # Python labs → labs/
        elif name.endswith('.py') and 'Lab' in name:
            dest = LABS / name
            shutil.copy2(f, dest)
            print(f"  🔬 {name} → {dest.relative_to(ROOT)}")
        
        # JSX interactive tools → tools/
        elif name.endswith('.jsx'):
            dest = TOOLS / name
            shutil.copy2(f, dest)
            print(f"  🎮 {name} → {dest.relative_to(ROOT)}")
        
        # Figures → docs/assets/figures/
        elif name.endswith('.png'):
            dest = DOCS / "assets" / "figures" / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dest)
            print(f"  🖼  {name} → {dest.relative_to(ROOT)}")


def create_placeholder_pages():
    """Create placeholder pages for sessions that don't have content yet."""
    for num, (week_num, week_dir, title) in SESSIONS.items():
        dest = DOCS / week_dir / f"session{num:02d}.md"
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(
                f"# Session {num}: {title}\n\n"
                f"*Coming soon — Week {week_num}*\n"
            )
            print(f"  📄 Created placeholder: {dest.relative_to(ROOT)}")


def main():
    print("=" * 50)
    print("  Organizing Math Bootcamp Content")
    print("=" * 50)
    
    ensure_dirs()
    
    print("\nCopying content files...")
    copy_content()
    
    print("\nCreating placeholders for missing sessions...")
    create_placeholder_pages()
    
    print("\n✅ Done! Run 'mkdocs serve' to preview the site.")
    print("   Run 'mkdocs gh-deploy' to deploy to GitHub Pages.")


if __name__ == "__main__":
    main()
