# Penetration Test Report & Executive Brief (Task 19)

!!! info "Downloadable Deliverables"
    Print-ready PDF copies are stored in the repository under `phase-4/docs/executive_brief.pdf` (1-page leadership summary) and `phase-4/docs/penetration_test_report.pdf` (12 CVSS v3.1-scored findings with Sprint 18 retest verification).

---

# Executive Security Brief ? Aura Workforce Platform

**Prepared for:** Executive Leadership & CEO, Zenith Nova Technologies  
**Prepared by:** Saranya S, Cybersecurity Engineering Intern  
**Date:** November 20, 2026 | **Engagement:** Aegis Shield Security Assessment  

---

## CEO 60-Second Summary (Three Key Takeaways)
1. **Before our fixes, a single compromised employee login or malicious web request could expose or alter every worker's salary and bank account record.**
2. **We tested the Aura Workforce platform end-to-end and fixed the 5 most dangerous flaws?blocking unauthorized salary lookups, payroll tampering, and mass data downloads.**
3. **The platform is safe to launch once leadership enforces mandatory two-step login (MFA) for HR administrators and approves ongoing monthly security checks.**

---

## What We Tested
We conducted a controlled, local security assessment of the **Aura Workforce HR & Payroll Platform**, covering employee login, salary viewing, bulk payroll exports, database encryption, tamper-evident audit logs, and automated security alerts. No production systems or real employee records were touched.

## The Biggest Risks We Found
* **Unauthorized Access to Peer Salaries:** Any logged-in employee could view another colleague's private net pay simply by changing an employee number in the web address.
* **Login & Database Manipulation:** Malicious text entered into the login form could trick the database into bypassing password checks or exposing sensitive records.
* **Unchecked Bulk Payroll Downloads:** A single HR account could export thousands of payroll rows at once without secondary approval or download rate limits.
* **Exposed Application Keys & Browser Scripts:** Weak session protections and unescaped profile text left employee accounts vulnerable to session hijacking.

## What Was Fixed & Verified (Sprint 18 Retest)
All **Top 5 Critical and High risks** were patched in application code and server configuration, then retested side by side:
* **Blocked Cross-Employee Salary Viewing:** Every salary request now verifies that the logged-in user owns that record (or holds an authorized HR/Admin role).
* **Locked Down Database Queries:** All login and lookup queries now separate user input from database commands, neutralizing manipulation attempts.
* **Enforced Dual-Control Payroll Exports:** Bulk payroll exports now require a second approval token, cap single exports at 100 rows, and enforce request rate limits.
* **Hardened Sessions & Web Headers:** Application secret keys moved out of source code into secure environment variables, and browser protections block script injection.

## What Is Left (Honest Residual Risk)
* **Stronger Login Verification (MFA):** Password-only logins remain vulnerable if an employee reuses a leaked password; hardware/app-based two-step verification is still required for HR and Admin staff.
* **Ongoing Software Updates:** Third-party software libraries must be checked monthly so newly discovered flaws are patched promptly after launch.

## Recommended Next Steps
1. **Require two-step verification (MFA)** for all HR and Admin accounts before opening the system to staff.
2. **Adopt the pre-release security checklist** so every future software update is automatically tested before going live.
3. **Run the 30-minute staff security briefing** on spotting fake payroll emails and reporting suspicious activity immediately.


---

# Penetration Test & Security Verification Report ? Aura Workforce

**Client / System:** Aura Workforce HR & Payroll Platform (Zenith Nova Technologies Simulation)  
**Assessment Lead:** Saranya S  
**Report Version:** 1.0 (Includes Sprint 18 Retest Verification)  
**Date:** November 20, 2026  

---

## 1. Executive Summary
Between Phases 1 and 4 of the Aegis Shield engagement, a structured grey-box penetration test and secure architecture review was conducted against the **Aura Workforce** HR and payroll application (`127.0.0.1` isolated lab environment). Testing evaluated authentication, object-level authorization, input handling, session security, cryptographic storage, audit log integrity, and SIEM detection coverage.

A total of **12 technical findings** were identified and scored using **CVSS v3.1**: **3 Critical**, **5 High**, **3 Medium**, and **1 Low**. During Sprint 18 (Task 18), the **Top 5 Critical/High findings (`F-01` through `F-05`)** plus **3 foundational infrastructure/data controls (`F-06` through `F-08`)** were remediated and verified via deterministic before-and-after retesting. Four remaining items (`F-09` through `F-12`) have documented compensating controls or scheduled post-launch actions.

| Severity | Total Identified | Mitigated & Verified | Open / Planned Post-Launch |
| :--- | :---: | :---: | :---: |
| **Critical (9.0?10.0)** | 3 | 3 (`F-01`, `F-02`, `F-03`) | 0 |
| **High (7.0?8.9)** | 5 | 4 (`F-04`, `F-05`, `F-07`, `F-08`) | 1 (`F-06` ? MFA enforcement) |
| **Medium (4.0?6.9)** | 3 | 1 (`F-09`) | 2 (`F-10`, `F-11`) |
| **Low (0.1?3.9)** | 1 | 0 | 1 (`F-12`) |
| **Total** | **12** | **8** | **4** |

---

## 2. Scope & Rules of Engagement
* **In-Scope Assets:**
  * Aura Workforce Payroll Portal (`Flask` web application & SQLite/PostgreSQL data layer)
  * Reverse Proxy & Perimeter Configuration (`Nginx` TLS/header/rate-limit policy)
  * Cryptographic Data Protection Module (`phase-2/src/data_protection.py`)
  * Tamper-Evident Audit Logger & SIEM Detection Pipeline (`phase-3/src/audit_logger.py`, `siem_detector.py`)
* **Out-of-Scope & Safety Boundaries:**
  * All testing was executed strictly inside an isolated local lab (`127.0.0.1`) using synthetic employee records (`alice`, `bob`, `hr_lead`). No live corporate infrastructure, real PII, or external networks were targeted.
* **Rules of Engagement:** Non-destructive testing, deterministic proof-of-concept validation, full evidence logging, and mandatory retest verification for all remediated findings.

---

## 3. Methodology & Tools
Assessment methodology aligned with the **OWASP Web Security Testing Guide (WSTG v4.2)** and **NIST SP 800-115**:
* **Threat Modeling & Architecture Review:** STRIDE decomposition across 5 trust boundaries and 4-role RBAC matrix (`Employee`, `Manager`, `HR`, `Admin`).
* **Static Application & Secret Analysis (SAST):** `Bandit`, `Semgrep`, and `Gitleaks` across Python application code and commit history.
* **Dynamic Application Security Testing (DAST) & Manual Verification:** `OWASP ZAP` baseline/active scan plus custom Python `Flask` test-client exploit verification (`phase-4/remediation/verify_remediation.py`).
* **Detection & Cryptography Verification:** Automated unit/tamper tests (`test_crypto.py`, `test_rbac.py`, `test_audit_logger.py`, `test_siem_detector.py`).

---

## 4. Severity Rating Method (CVSS v3.1)
All findings are scored using the **Common Vulnerability Scoring System (CVSS v3.1)** Base Metric group (`AV`, `AC`, `PR`, `UI`, `S`, `C`, `I`, `A`) paired with business impact context for HR/payroll confidentiality and financial integrity:
* **Critical (9.0 ? 10.0):** Direct unauthenticated compromise, full database read/write, or cross-tenant exposure of all employee payroll/bank records.
* **High (7.0 ? 8.9):** Authenticated privilege escalation, mass PII export without dual control, or script execution in privileged HR sessions.
* **Medium (4.0 ? 6.9):** Missing defense-in-depth headers, verbose error leakage, or dependency hygiene gaps requiring secondary conditions.
* **Low (0.1 ? 3.9):** Minor hardening improvements with minimal standalone exploitability.

---

## 5. Detailed Technical Findings & Retest Results

### F-01: SQL Injection in Employee Authentication & Lookup
* **CVSS v3.1 Score:** `9.8 (Critical)` ? `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`
* **Linked Risk:** `R-01`
* **Reproduction Steps:** Submit `' OR '1'='1` in the `username` POST parameter on `/login` against the unparameterized baseline query.
* **Evidence:** Vulnerable baseline query concatenated raw user input directly into SQL (`WHERE username = '' OR '1'='1'`), returning row 1 (`alice`) without a valid password check.
* **Business Impact:** Full authentication bypass and unauthorized read/write access to all employee salaries, tax IDs, and bank routing numbers.
* **Fix Implemented:** Replaced string-interpolated queries with parameterized SQL placeholders (`WHERE username = ?`) and timing-safe `werkzeug.security.check_password_hash` verification (`phase-4/remediation/payroll_portal/app.py`).
* **Retest Result:** **CLOSED (VERIFIED)** ? `POST /login` with `' OR '1'='1` returned `HTTP 401: bad login`.

### F-02: Broken Object-Level Authorization (IDOR) on Payslip Endpoint
* **CVSS v3.1 Score:** `9.1 (Critical)` ? `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N`
* **Linked Risk:** `R-02`
* **Reproduction Steps:** Authenticate as standard `employee` (`uid=1`, `alice`) and issue `GET /salary/2` targeting colleague `bob`.
* **Evidence:** Vulnerable endpoint queried `payslips WHERE employee_id = 2` without checking session ownership, returning Bob's compensation (`[92000.0]`).
* **Business Impact:** Any employee could enumerate sequential employee IDs to harvest the entire company's compensation structure, causing severe privacy breaches and legal liability.
* **Fix Implemented:** Enforced server-side ownership validation (`current_uid != emp_id and user_role not in ["admin", "hr"]` -> `HTTP 403`) on `/salary/<int:emp_id>`.
* **Retest Result:** **CLOSED (VERIFIED)** ? `GET /salary/2` by `uid=1` returned `HTTP 403: Forbidden: You cannot view compensation for another employee`.

### F-03: Hardcoded Fallback Secret Key & Weak Session Cookie Posture
* **CVSS v3.1 Score:** `9.0 (Critical)` ? `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:N`
* **Linked Risk:** `R-03`
* **Reproduction Steps:** Inspect application startup configuration and session cookie attributes (`Set-Cookie`) during login.
* **Evidence:** Static fallback secret key in source code and missing `HttpOnly`, `Secure`, and `SameSite=Strict` cookie flags enabled session cookie forgery or theft.
* **Business Impact:** Attackers possessing the fallback key could forge signed Flask session cookies as an `admin` or `hr` user and approve fraudulent payroll changes.
* **Fix Implemented:** Enforced environment-sourced `FLASK_SECRET_KEY` (raising `RuntimeError` in production if unset) and enabled `SESSION_COOKIE_HTTPONLY=True`, `SESSION_COOKIE_SECURE=True`, and `SESSION_COOKIE_SAMESITE="Strict"`.
* **Retest Result:** **CLOSED (VERIFIED)** ? Verified via static assertion and live Flask config inspection.

### F-04: Unrestricted Bulk Payroll Export Without Dual Approval
* **CVSS v3.1 Score:** `8.2 (High)` ? `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:U/C:H/I:N/A:L`
* **Linked Risk:** `R-04`
* **Reproduction Steps:** Authenticate as a single `hr` user (`uid=3`) and submit `POST /export/payroll` requesting 5,000 records with no secondary approver token.
* **Evidence:** Baseline allowed a single HR account to dump the entire payroll table in one unthrottled request.
* **Business Impact:** Insider threat or compromised HR credentials could exfiltrate the complete employee payroll dataset in seconds without detection.
* **Fix Implemented:** Enforced Separation of Duties (`SOD-APPROVED-*` dual-control approval token required), capped single-request exports at 100 rows, and added Nginx `limit_req_zone` throttling (`10r/s` API, `5r/m` login) in `nginx_hardened.conf`.
* **Retest Result:** **CLOSED (VERIFIED)** ? Unapproved export returned `HTTP 403`; approved 50-row export succeeded (`HTTP 200`).

### F-05: Reflected/Stored Cross-Site Scripting (XSS) in Employee Profile
* **CVSS v3.1 Score:** `7.5 (High)` ? `CVSS:3.1/AV:N/AC:L/PR:L/UI:R/S:C/C:H/I:L/A:N`
* **Linked Risk:** `R-05`
* **Reproduction Steps:** Request `GET /profile?bio=<script>alert(1)</script>` and inspect the rendered HTML response.
* **Evidence:** Vulnerable template rendered raw `bio` text unescaped, executing arbitrary JavaScript in any HR reviewer's browser viewing that profile.
* **Business Impact:** Session hijacking and unauthorized payroll actions executed inside an HR administrator's browser context.
* **Fix Implemented:** Applied strict `html.escape(bio, quote=True)` output encoding plus restrictive `Content-Security-Policy` headers.
* **Retest Result:** **CLOSED (VERIFIED)** ? Output rendered safely as `<div class='bio'>&lt;script&gt;alert(1)&lt;/script&gt;</div>`.

### F-06: Absence of Hardware/TOTP Multi-Factor Authentication (MFA) on Privileged Roles
* **CVSS v3.1 Score:** `7.4 (High)` ? `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`
* **Linked Risk:** `R-06`
* **Reproduction Steps:** Authenticate to `/login` as `hr_lead` using only username and password credentials.
* **Evidence:** Authentication succeeds after a single password check without a second factor challenge.
* **Business Impact:** Password spraying or credential stuffing against an HR account grants direct access to payroll workflows.
* **Fix / Compensating Control:** Account lockout policy (`POL-02`) and SIEM brute-force alerting (`siem_detector.py`) are active; TOTP/WebAuthn MFA enforcement is scheduled as a mandatory pre-go-live condition.
* **Retest Result:** **OPEN ? CONDITIONALLY MITIGATED** (Compensating SIEM detection verified; MFA required prior to production launch).

### F-07: Plaintext Storage of Sensitive Salary & Bank Account Columns
* **CVSS v3.1 Score:** `7.5 (High)` ? `CVSS:3.1/AV:L/AC:L/PR:H/UI:N/S:U/C:H/I:N/A:N`
* **Linked Risk:** `R-08`
* **Reproduction Steps:** Query database storage rows directly without application decryption helpers.
* **Evidence:** Initial schema stored `net_pay` and bank account fields in cleartext, exposing data to database snapshot leaks.
* **Business Impact:** Exposure of database backups compromises all employee financial identifiers.
* **Fix Implemented:** Implemented field-level authenticated encryption (`Fernet` AES-128-CBC + HMAC-SHA256) in `phase-2/src/data_protection.py`.
* **Retest Result:** **CLOSED (VERIFIED)** ? `test_crypto.py` confirms ciphertext storage and authenticated decryption.

### F-08: Mutable Audit Logs Vulnerable to Silent Tampering
* **CVSS v3.1 Score:** `7.1 (High)` ? `CVSS:3.1/AV:L/AC:L/PR:H/UI:N/S:U/C:N/I:H/A:L`
* **Linked Risk:** `R-07`
* **Reproduction Steps:** Modify a single character in a historical payroll approval log line and run integrity verification.
* **Evidence:** Standard flat-file logs allowed silent post-incident alteration of approver IDs or salary amounts.
* **Business Impact:** Compromises forensic investigations and regulatory audit compliance.
* **Fix Implemented:** Implemented cryptographic SHA-256 hash-chaining (`prev_hash` -> `entry_hash`) in `phase-3/src/audit_logger.py`.
* **Retest Result:** **CLOSED (VERIFIED)** ? `demo_audit_tampering.py` and `test_audit_logger.py` detect single-byte modification immediately.

### F-09: Missing Reverse Proxy Security Headers (CSP, HSTS, X-Frame-Options)
* **CVSS v3.1 Score:** `6.1 (Medium)` ? `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N`
* **Linked Risk:** `R-09`
* **Reproduction Steps:** Inspect HTTP response headers from the application and reverse proxy during baseline ZAP scan.
* **Evidence:** `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`, and `Strict-Transport-Security` headers were absent.
* **Business Impact:** Increases exposure to clickjacking and MIME-sniffing attacks.
* **Fix Implemented:** Added all security headers in both Flask `@app.after_request` and `phase-4/remediation/nginx_hardened.conf`.
* **Retest Result:** **CLOSED (VERIFIED)** ? Automated test confirmed `X-Frame-Options: DENY` and strict CSP headers on responses.

### F-10: Automated Dependency Vulnerability Scanning Not Yet Scheduled Nightly
* **CVSS v3.1 Score:** `5.3 (Medium)` ? `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:L/A:L`
* **Linked Risk:** `R-14`
* **Reproduction Steps:** Review `.github/workflows/` for scheduled `pip-audit` or Dependabot checks.
* **Evidence:** Dependencies are pinned in `requirements.txt`, but automated nightly CVE checks are not yet active in CI.
* **Business Impact:** Newly disclosed vulnerabilities in third-party packages could go unnoticed between manual reviews.
* **Fix / Plan:** Add scheduled CI dependency audit workflow during Task 20 handover.
* **Retest Result:** **OPEN (PLANNED FOR SPRINT 20 HANDOVER)**.

### F-11: Verbose Stack Trace Risk If Debug Flag Is Misconfigured
* **CVSS v3.1 Score:** `4.8 (Medium)` ? `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:N/A:N`
* **Linked Risk:** `R-11`
* **Reproduction Steps:** Verify `app.run(..., debug=False)` and CI SAST rules checking for `debug=True`.
* **Evidence:** Production entrypoint explicitly sets `debug=False`, though custom global 500 JSON error handlers should be standardized across all blueprints.
* **Business Impact:** Prevents accidental disclosure of internal file paths or framework versions during unhandled exceptions.
* **Fix / Plan:** Enforce Bandit `B201` check in CI regression checklist (`phase-4/docs/regression_checklist.md`).
* **Retest Result:** **MITIGATED IN CODE / MONITORED VIA CI**.

### F-12: Missing `security.txt` Vulnerability Disclosure Contact File
* **CVSS v3.1 Score:** `3.1 (Low)` ? `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:L/A:N`
* **Linked Risk:** `R-15`
* **Reproduction Steps:** Request `GET /.well-known/security.txt` on the web root.
* **Evidence:** Endpoint returns `HTTP 404`, providing no standardized contact address for external security researchers.
* **Business Impact:** Delays responsible disclosure of potential external findings.
* **Fix / Plan:** Publish RFC 9116 `/.well-known/security.txt` at production DNS cutover.
* **Retest Result:** **OPEN (LOW PRIORITY)**.

---

## 6. Positive Security Observations
Good engineering controls were already established during Phases 2 and 3 and deserve explicit recognition:
1. **Tamper-Evident SHA-256 Audit Chain (`phase-3/src/audit_logger.py`):** Every sensitive payroll and access event links cryptographically to its predecessor, providing strong non-repudiation.
2. **Authenticated Field-Level Encryption (`phase-2/src/data_protection.py`):** Use of `Fernet` (AES-128-CBC + HMAC) protects sensitive salary fields even if raw database rows are inspected.
3. **4-Role Least-Privilege RBAC Design (`test_rbac.py`):** Clear separation between `Employee`, `Manager`, `HR`, and `Admin` roles prevented horizontal privilege overlap once enforced at the endpoint layer.
4. **Multi-Source SIEM Correlation (`phase-3/src/siem_detector.py`):** Automated detection rules flag brute-force bursts, off-hours bulk exports, and audit-chain breaks with clear SOC triage playbooks.
5. **Localhost Lab Isolation (`127.0.0.1`):** All vulnerable baseline testing remained strictly bound to loopback interfaces, preventing accidental exposure.

---

## 7. Retest Summary (Sprint 18 Verification)
All **Top 5 Critical/High findings (`F-01` to `F-05`)** were retested using `phase-4/remediation/verify_remediation.py` (evidence screenshot: `phase-4/evidence/day18-remediation-verification.png`):
* **`F-01` (SQLi):** Confirmed `HTTP 401` rejection on `' OR '1'='1`.
* **`F-02` (IDOR):** Confirmed `HTTP 403` block when `uid=1` requests `/salary/2`.
* **`F-03` (Secrets/Cookies):** Confirmed `FLASK_SECRET_KEY` environment enforcement and `HttpOnly`/`Secure`/`SameSite=Strict` flags.
* **`F-04` (Bulk Export SoD):** Confirmed `HTTP 403` without `SOD-APPROVED-*` token and `HTTP 200` with valid approval token + Nginx rate limiting.
* **`F-05` (XSS & Headers):** Confirmed HTML entity escaping (`&lt;script&gt;`) and `CSP` / `X-Frame-Options: DENY` headers.

---

## 8. Appendix ? Evidence & Artifact Index
* **Remediated Application & Proxy Config:** `phase-4/remediation/payroll_portal/app.py`, `phase-4/remediation/nginx_hardened.conf`
* **Automated Retest Script & Screenshot:** `phase-4/remediation/verify_remediation.py`, `phase-4/evidence/day18-remediation-verification.png`
* **Side-by-Side Before/After Matrix:** `phase-4/docs/remediation_before_after.md`
* **Pre-Release Regression Checklist:** `phase-4/docs/regression_checklist.md`
* **Enterprise Risk Register:** `phase-4/docs/risk_register.xlsx`

