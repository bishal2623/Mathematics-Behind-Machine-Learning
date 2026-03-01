# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| Latest  | ✅ Yes    |

## Reporting a Vulnerability

This is a hackathon/educational project.

If you find a security issue, please **do not open a public issue**.
Instead, email: **bishalsaha2623@gmail.com**

I will respond within 48 hours.

## Known Limitations

- This app uses SQLite which is file-based — not recommended for large scale production
- No user authentication system currently implemented
- Runs on HTTP locally — use HTTPS in production (Render handles this automatically)
```

4. Replace `your-email@gmail.com` with your actual email
5. Click **"Commit changes"**

---

## Step 3 — Add a `.gitignore` file

This stops unnecessary files from being pushed to GitHub. Create a new file called `.gitignore` in your `techneon` folder with this content:
```
# Database (resets on each deploy anyway)
leaderboard.db

# Python cache
__pycache__/
*.pyc
*.pyo

# Environment
.env
venv/
env/

# VS Code
.vscode/

# OS files
.DS_Store
Thumbs.db
```

Then push it:
```
git add .
git commit -m "add gitignore"
git push
