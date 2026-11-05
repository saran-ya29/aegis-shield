# Day 12: Secure Code Review & Secrets Scanning Report

## Executive Summary
A comprehensive security review was conducted on the `payroll_portal` application using automated static application security testing (SAST via Bandit), dependency scanning (via pip-audit), and manual code inspection. The application contained 11 planted vulnerabilities spanning the OWASP Top 10, including hardcoded secrets, remote code execution vectors, and broken access controls. Three high-risk functions were remediated and verified clean through re-scanning.

---

## 1. Planted Vulnerabilities Assessment (11/11 Identified)

| # | File | Vulnerability Description | OWASP Category | Severity | Detection Method | Remediation Applied |
|---|------|---------------------------|----------------|----------|------------------|---------------------|
| 1 | `app.py` | Hardcoded Flask session secret key | A02: Cryptographic Failures / A05: Security Misconfiguration | High | Bandit (B105) | Load from system environment (`os.environ.get`) or key vault. |
| 2 | `app.py` | Hardcoded AWS API access & secret keys | A02: Cryptographic Failures / Secrets Exposure | Critical | Bandit (B105) | Removed credentials; use IAM instance roles or secrets manager. |
| 3 | `app.py` | Insecure MD5 hashing for passwords | A02: Cryptographic Failures | High | Bandit (B324) | Replaced with salted Werkzeug `generate_password_hash` / `check_password_hash`. |
| 4 | `app.py` | SQL injection in `/login` endpoint via format string | A03: Injection | Critical | Bandit (B608) | Converted to parameterized prepared query (`?`). |
| 5 | `app.py` | Missing authorization on `/salary/<id>` (IDOR) | A01: Broken Access Control | Critical | **Manual Code Review** (Missed by SAST) | Implemented session identity verification and role-based validation. |
| 6 | `app.py` | Server-Side Template Injection (SSTI) / XSS in `/search` | A03: Injection | High | **Manual Code Review** (Missed by SAST) | Render via static Jinja2 template files with auto-escaping enabled. |
| 7 | `app.py` | Path traversal in `/download` endpoint | A01: Broken Access Control | High | **Manual Code Review** (Missed by SAST) | Whitelist allowed filenames; sanitize using `werkzeug.security.safe_join`. |
| 8 | `app.py` | Insecure deserialization via `pickle.loads` in `/import` | A08: Software and Data Integrity Failures | Critical | Bandit (B301, B403) | Replaced arbitrary object deserialization with strict JSON parsing. |
| 9 | `app.py` | Exposed debug mode and binding to `0.0.0.0` | A05: Security Misconfiguration | High | Bandit (B201, B104) | Disabled debug mode (`debug=False`) and bound strictly to `127.0.0.1`. |
| 10 | `.env` | Plaintext production credentials stored in repository | A02: Cryptographic Failures | High | **Manual Code Review** (Missed by Bandit) | Add `.env` to `.gitignore`, purge commit history, and rotate passwords. |
| 11 | `requirements.txt` | 68 known CVEs across outdated dependencies | A06: Vulnerable and Outdated Components | High | pip-audit | Pinned modern, patched versions in package manifests and integrated CI audit gates. |

---

## 2. Tool Comparison: What Automated Tools Missed

* **Bandit (SAST):** Excelled at signature-based syntactic checks (hardcoded secrets patterns, banned modules like `pickle`, weak cryptographic algorithms like MD5, and SQL string formatting). However, it completely missed:
  * **Broken Access Control / IDOR:** Static scanners do not understand business logic or authorization models, failing to detect that `/salary/<id>` allowed arbitrary lookups without checking user identity.
  * **Path Traversal & SSTI:** Without explicit taint-tracking configuration, string concatenations inside `send_file` and `render_template_string` were overlooked.
  * **Non-Code Files:** Bandit only analyzes Python source files (`.py`), completely ignoring plaintext database passwords in `.env` and outdated libraries in `requirements.txt`.
* **pip-audit (SCA):** Identified 68 known CVEs across transitive dependencies, but cannot assess application logic.
* **Key Takeaway:** Relying on a single automated tool creates a dangerous false sense of security. SAST must be paired with Software Composition Analysis (SCA), secrets scanners (Gitleaks), and human-led threat modeling and manual code review.

---

## 3. Real-World Handling: Secrets Committed in Git History

If a sensitive production secret is committed to a Git repository:
1. **Immediate Revocation & Rotation:** Treat the secret as compromised immediately upon push. Revoke and rotate the credential in the downstream service (AWS IAM, database, API provider).
2. **Git History Purge:** Use tools like `git-filter-repo` or BFG Repo-Cleaner to rewrite history and erase the secret from all branch commits and tags.
3. **Repository Quarantine:** Force-push the cleansed history and invalidate all cached builds or CI/CD runner environments.
4. **Preventative Controls:** Deploy pre-commit hooks (`gitleaks protect --staged`) and centralized secret push-protection policies on GitHub/GitLab.

---

## 4. Verification Evidence

* **Initial Scan Findings:** 8 findings detected by Bandit; 68 CVEs detected by pip-audit.
* **Remediation Verification:** Following remediation of `login`, `salary`, and `import_data`, Bandit re-scan confirmed **0 issues identified** (`evidence/day12-bandit-clean-scan.png`).