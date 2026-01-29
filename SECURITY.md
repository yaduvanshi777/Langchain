# Security Best Practices for This Repository

## 🔒 API Key Protection

This repository is configured to **NEVER** push API keys to GitHub.

### What's Protected

The `.gitignore` file blocks:
- ✅ `.env` files (all variants)
- ✅ `*.key` files
- ✅ `*.pem` files
- ✅ `secrets.json`
- ✅ `credentials.json`
- ✅ `config.json`

### How to Use API Keys Safely

1. **Copy the template**:
   ```bash
   cp .env.example .env
   ```

2. **Add your keys to `.env`**:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

3. **NEVER commit `.env`**:
   - The `.env` file is in `.gitignore`
   - Git will ignore it automatically
   - Your keys stay local only

### Verify Before Pushing

Always check what you're about to push:

```bash
# Check git status
git status

# Verify .env is not tracked
git ls-files | grep .env

# Should return nothing - if it shows .env, DO NOT PUSH!
```

### If You Accidentally Committed Keys

1. **Immediately revoke the API key** at:
   - OpenAI: https://platform.openai.com/api-keys
   - Anthropic: https://console.anthropic.com/

2. **Remove from git history**:
   ```bash
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch .env" \
     --prune-empty --tag-name-filter cat -- --all
   ```

3. **Force push** (if already pushed):
   ```bash
   git push origin --force --all
   ```

4. **Generate new API keys**

## 📁 What Gets Pushed to GitHub

✅ **Safe to push**:
- Source code (`.py` files)
- Documentation (`.md` files)
- Configuration templates (`.env.example`)
- Requirements (`requirements.txt`)
- Scripts (`start.sh`, etc.)

❌ **NEVER push**:
- `.env` files
- API keys
- Credentials
- User data
- Database files
- Cache files

## 🔍 Pre-Commit Checklist

Before every `git push`:

- [ ] Check `git status` - no `.env` files
- [ ] Review changes with `git diff`
- [ ] Verify `.gitignore` is working
- [ ] No secrets in code comments
- [ ] No hardcoded API keys

## 🛡️ Additional Security

### Use Environment Variables

```python
# ✅ GOOD - Uses environment variables
import os
api_key = os.getenv("OPENAI_API_KEY")

# ❌ BAD - Hardcoded key
api_key = "sk-abc123..."  # NEVER DO THIS!
```

### Use Streamlit Secrets (for deployment)

For Streamlit Cloud deployment:
1. Go to app settings
2. Add secrets in the Secrets section
3. Never commit secrets to code

## 📚 Resources

- [GitHub Security Best Practices](https://docs.github.com/en/code-security)
- [OpenAI API Key Safety](https://platform.openai.com/docs/guides/safety-best-practices)
- [Git Secrets Tool](https://github.com/awslabs/git-secrets)

---

**Remember**: If you're unsure, DON'T PUSH. Better safe than sorry!
