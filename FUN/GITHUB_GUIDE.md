# 🐙 GitHub Guide for Business Card Scanner

## What is GitHub?

GitHub is like **Google Drive for code**. It:
- ✅ Backs up your code safely in the cloud
- ✅ Lets you track all changes you make
- ✅ Makes it easy to share code with others
- ✅ Helps you collaborate with teammates

## Important: GitHub is NOT a Running Platform

❌ GitHub does **NOT** run your Python scripts  
✅ GitHub **STORES** your code  
✅ You still **RUN** the scripts on **your computer**

Think of it like this:
- **GitHub** = Where your code lives (the cloud)
- **Your computer** = Where your code runs (execution)

## How to Upload Your Project to GitHub

### Step 1: Create a GitHub Account
1. Go to https://github.com
2. Click "Sign up"
3. Create your account (it's free!)

### Step 2: Create a New Repository
1. Click the **+** button (top right) → "New repository"
2. Name it: `business-card-scanner`
3. Add description: "OCR-based business card scanner that exports to Excel"
4. Choose **Public** (anyone can see) or **Private** (only you)
5. Click **"Create repository"**

### Step 3: Upload Your Code

**Option A: Using GitHub Web Interface (Easiest)**
1. On your new repository page, click "uploading an existing file"
2. Drag and drop ALL files from your FUN folder
3. Add commit message: "Initial commit - Business Card Scanner"
4. Click "Commit changes"

**Option B: Using Git Command Line (More Professional)**

First, install Git:
- Windows: https://git-scm.com/download/win
- Mac: `brew install git`
- Linux: `sudo apt-get install git`

Then in your FUN folder:
```bash
# Initialize git
git init

# Add all files
git add .

# Make your first commit
git commit -m "Initial commit - Business Card Scanner"

# Connect to GitHub (replace YOUR-USERNAME)
git remote add origin https://github.com/YOUR-USERNAME/business-card-scanner.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## What Gets Uploaded?

✅ **Uploaded to GitHub:**
- All Python scripts (`.py` files)
- Documentation (`.md` files)
- `requirements.txt`
- `.gitignore`
- Sample card image

❌ **NOT Uploaded (Thanks to .gitignore):**
- Your personal business card photos
- Excel output files
- Processed images folder
- Python cache files

This protects your privacy! Your actual business card scans stay private on your computer.

## Using Your Project from Another Computer

If you want to use this on another computer:

```bash
# 1. Download from GitHub
git clone https://github.com/YOUR-USERNAME/business-card-scanner.git

# 2. Go into the folder
cd business-card-scanner

# 3. Install requirements
pip install -r requirements.txt

# 4. Install Tesseract OCR (see README.md)

# 5. Use it!
python auto_scan_folder.py
```

## Updating Your GitHub Repository

After making changes to your code:

```bash
# Save all changes
git add .

# Describe what you changed
git commit -m "Added feature: improved email detection"

# Upload to GitHub
git push
```

## Why Use GitHub for This Project?

### ✅ Benefits
1. **Backup** - Never lose your code
2. **Version History** - See all changes over time
3. **Share** - Let friends/colleagues use it too
4. **Portfolio** - Show off your coding projects
5. **Collaboration** - Others can improve it

### 🤔 Alternative: Keep it Local
If you just want to use it yourself:
- Keep the FUN folder on your computer
- No need for GitHub
- Works perfectly fine!

## Quick Reference

| Task | Command |
|------|---------|
| Upload for first time | `git init` → `git add .` → `git commit` → `git push` |
| Update after changes | `git add .` → `git commit -m "message"` → `git push` |
| Download to new computer | `git clone https://github.com/...` |
| Check what changed | `git status` |

## Need Help?

- GitHub Guides: https://guides.github.com
- Git Basics: https://git-scm.com/book/en/v2
- Ask ChatGPT or Claude for Git help!

---

**Remember:** GitHub stores your code, but you run it on your computer! 🚀
