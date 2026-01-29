# 🔒 Pre-Commit Checklist

Before pushing to GitHub, verify:

## ✅ Security Check

```bash
# 1. Verify .env is NOT tracked
git ls-files | grep .env
# Should return NOTHING

# 2. Check what you're about to commit
git status

# 3. Review changes
git diff

# 4. Ensure no secrets in code
grep -r "sk-" --include="*.py" .
grep -r "API_KEY.*=" --include="*.py" .
```

## ✅ Files to Commit

**Safe to push:**
- ✅ Source code (`.py` files)
- ✅ Documentation (`.md` files)
- ✅ `.env.example` (template only)
- ✅ `requirements.txt`
- ✅ Scripts (`.sh` files)
- ✅ `.gitignore`

**NEVER push:**
- ❌ `.env` (contains real API keys)
- ❌ `*.key`, `*.pem` files
- ❌ `secrets.json`, `credentials.json`
- ❌ Database files (`.db`, `.sqlite`)
- ❌ Cache directories (`chroma_db/`, `__pycache__/`)

## 🚀 Safe Push Commands

```bash
# Add files
git add .

# Check what's staged (IMPORTANT!)
git status

# Commit
git commit -m "Your commit message"

# Push
git push origin main
```

## ⚠️ If You See .env in git status

**STOP! Do NOT push!**

```bash
# Remove from staging
git reset .env

# Verify it's in .gitignore
cat .gitignore | grep .env

# Should show:
# .env
# .env.local
# .env.*.local
```

## 🛡️ Double Check

Before every push:

1. [ ] Run `git status` - no `.env` files
2. [ ] Run `git diff --cached` - review changes
3. [ ] Check `.gitignore` is working
4. [ ] No hardcoded API keys in code
5. [ ] All secrets use environment variables

## 📝 Good Commit Messages

```bash
# ✅ Good
git commit -m "Add RAG document Q&A feature"
git commit -m "Fix: Update faiss-cpu version for Python 3.12"
git commit -m "Docs: Add security best practices guide"

# ❌ Bad
git commit -m "updates"
git commit -m "fix"
git commit -m "wip"
```

## 🔍 Final Verification

After pushing, check GitHub:

1. Go to your repository on GitHub
2. Browse files - ensure no `.env` file
3. Check recent commits - no secrets visible
4. Review `.gitignore` is present

---

**Remember: It's better to be paranoid than sorry!**
