# Mathematics Bootcamp — CS & AI Foundations

A 6-week intensive course covering linear algebra, multivariable calculus, and their applications to machine learning, optimization, computer graphics, and AI.

**Live site:** [https://YOUR_USERNAME.github.io/math-bootcamp/](https://YOUR_USERNAME.github.io/math-bootcamp/)

---

## 🚀 Quick Setup (5 minutes)

### 1. Create the GitHub Repository

```bash
# Create a new repo on GitHub called "math-bootcamp", then:
git clone https://github.com/YOUR_USERNAME/math-bootcamp.git
cd math-bootcamp
```

Or if starting from this template:

```bash
# Copy all these files into your cloned repo
cp -r /path/to/this/folder/* ./math-bootcamp/
```

### 2. Install MkDocs

```bash
pip install mkdocs-material pymdown-extensions
```

### 3. Add Your Content

Place all your session files into the `content/` folder:

```
content/
├── Session_2_Dot_Product_and_Similarity.md
├── Session_3_Cross_Product_Lines_Planes.md
├── ...
├── Session_10_Linear_Transformations.ipynb
├── Session_10_Linear_Transformations.md
├── Session_10_Interactive_Explorer.jsx
├── Session_2_Python_Lab.py
└── *.png (figures)
```

Then run the organizer:

```bash
python organize_content.py
```

This copies files into the correct MkDocs directory structure.

### 4. Preview Locally

```bash
mkdocs serve
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

### 5. Deploy to GitHub Pages

**Option A: Manual deploy**

```bash
mkdocs gh-deploy
```

**Option B: Automatic (recommended)**

The included GitHub Actions workflow (`.github/workflows/deploy.yml`) auto-deploys on every push to `main`.

Just push your code:

```bash
git add .
git commit -m "Initial course content"
git push origin main
```

Then go to your repo's **Settings → Pages → Source** and select **GitHub Actions**.

### 6. Update the URLs

Search and replace `YOUR_USERNAME` in these files:
- `mkdocs.yml` (site_url, repo_url)
- `docs/index.md`
- `docs/resources/notebooks.md`

---

## 📁 Project Structure

```
math-bootcamp/
├── mkdocs.yml              # Site configuration
├── organize_content.py     # Content organizer script
├── README.md
│
├── docs/                   # MkDocs source (becomes the website)
│   ├── index.md            # Homepage
│   ├── schedule.md         # Full course schedule
│   ├── assets/
│   │   ├── custom.css
│   │   └── figures/        # Generated plots
│   ├── week1/
│   │   ├── session01.md
│   │   ├── session02.md
│   │   ├── session03.md
│   │   └── session04.md
│   ├── week2/
│   │   ├── session05.md    
│   │   └── ...
│   ├── week3/
│   │   └── ...
│   └── resources/
│       ├── notebooks.md
│       ├── tools.md
│       └── videos.md
│
├── notebooks/              # Jupyter notebooks (linked from site)
│   ├── Session_9_Row_Column_Space_Rank.ipynb
│   ├── Session_10_Linear_Transformations.ipynb
│   └── ...
│
├── labs/                   # Standalone Python lab scripts
│   ├── Session_2_Python_Lab.py
│   └── ...
│
├── tools/                  # React interactive tools (.jsx)
│   ├── Session_2_Interactive_Explorer.jsx
│   └── ...
│
├── content/                # Drop raw files here, run organize_content.py
│
└── .github/workflows/
    └── deploy.yml          # Auto-deploy to GitHub Pages
```

---

## 📝 Adding New Sessions

When you create a new session:

1. Drop the `.md`, `.ipynb`, `.py`, and `.jsx` files into `content/`
2. Run `python organize_content.py`
3. Update `mkdocs.yml` nav section if adding new weeks
4. Commit and push — the site auto-deploys

---

## 🛠 Technical Details

- **Site generator:** [MkDocs](https://www.mkdocs.org/) with [Material theme](https://squidfunk.github.io/mkdocs-material/)
- **Math rendering:** MathJax 3
- **Hosting:** GitHub Pages (free)
- **Auto-deploy:** GitHub Actions
- **Interactive tools:** React (standalone JSX files)
- **Notebooks:** Jupyter, linkable to Google Colab

---

## 📄 License

Course materials for personal educational use.
