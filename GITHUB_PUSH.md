# How to Push to GitHub

Follow these steps to push your code to GitHub.

## Prerequisites

1. **Git installed** - Download from [git-scm.com](https://git-scm.com)
2. **GitHub account** - Sign up at [github.com](https://github.com)
3. **GitHub CLI** (optional but recommended) - [Install gh](https://cli.github.com)

---

## Method 1: Using GitHub CLI (Recommended)

### Step 1: Authenticate with GitHub

```bash
gh auth login
```

Follow the prompts:
- GitHub.com → HTTPS → Log in with web browser
- Authentication successful

### Step 2: Create a New Repository

```bash
cd c:/Users/Venugopal6365/Desktop/tracker
gh repo create study-tracker --public --source=. --push
```

Or if repo already exists:

```bash
gh repo create study-tracker --public
```

Then add your remote:

```bash
git remote add origin https://github.com/YOUR_USERNAME/study-tracker.git
```

### Step 3: Push Your Code

```bash
git add .
git commit -m "Initial commit - Study Tracker app"
git push -u origin main
```

---

## Method 2: Using Git Bash

### Step 1: Configure Git (First Time Only)

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 2: Initialize Git Repository

```bash
cd c:/Users/Venugopal6365/Desktop/tracker
git init
git add .
git commit -m "Initial commit"
```

### Step 3: Create Repository on GitHub

1. Go to [github.com](https://github.com)
2. Click **+** → **New repository**
3. Name: `study-tracker`
4. Click **Create repository**
5. Copy the repository URL

### Step 4: Add Remote and Push

```bash
git remote add origin https://github.com/YOUR_USERNAME/study-tracker.git
git push -u origin main
```

---

## Git Commands Cheat Sheet

| Command | Description |
|---------|-------------|
| `git status` | Check current status |
| `git add .` | Stage all changes |
| `git commit -m "message"` | Commit changes |
| `git push` | Push to GitHub |
| `git pull` | Pull from GitHub |
| `git log` | View commit history |

---

## Troubleshooting

### "gh: command not found"
Install GitHub CLI from: https://cli.github.com

### Permission Denied
Generate a personal access token:
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token with `repo` scope
3. Use token as password when prompted

### Large Files
If you have large files, use Git LFS:
```bash
git lfs install
git lfs track "*.psd"
git add .
git push
