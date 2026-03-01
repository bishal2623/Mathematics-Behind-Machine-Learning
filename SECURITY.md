# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| Latest (v2.0) | ✅ Active |
| Older versions | ❌ No |

## Reporting a Vulnerability

This is an educational hackathon project built for **TECHNEON 2026**.

If you discover a security vulnerability, please **do not open a public GitHub issue**.

Instead, contact me directly:

- 📧 **Email:** bishal2623@gmail.com
- 🐙 **GitHub:** [@bishal2623](https://github.com/bishal2623)

I will acknowledge your report within **48 hours** and provide a fix within **7 days** if the vulnerability is valid.

## Security Measures in Place

- ✅ Input sanitization on all user-facing text fields (name capped at 30 chars)
- ✅ SQL queries use parameterized statements — protected against SQL injection
- ✅ CORS handled via Flask-CORS
- ✅ HTTPS enforced automatically by Render on deployment
- ✅ No passwords or sensitive user data stored — only name and quiz score

## Known Limitations

- 🔸 SQLite is file-based — suitable for small scale, not for thousands of concurrent users
- 🔸 No user authentication system — leaderboard names are self-reported
- 🔸 No rate limiting on API endpoints currently implemented

## Scope

| Area | Status |
|------|--------|
| SQL Injection | ✅ Protected |
| XSS (Cross-site scripting) | ⚠️ Basic protection |
| Authentication bypass | ➖ Not applicable (no auth system) |
| Data exposure | ✅ No sensitive data stored |

---

*This project is open source under the MIT License.*
