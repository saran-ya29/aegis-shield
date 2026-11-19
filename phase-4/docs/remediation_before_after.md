# Task 18 ? Before & After Remediation Evidence (Top 5 Findings)

| Finding (Risk) | Vulnerability | Before (Vulnerable Baseline) | After (Verified Retest Proof) | Status |
| :--- | :--- | :--- | :--- | :---: |
| **F-01 (R-01)** | SQL Injection in Login/Lookup | VULNERABLE: Unparameterized SQL returned row 1 ('alice') without password match | MITIGATED: Parameterized query rejected SQLi payload (HTTP 401: bad login) | **Closed (Verified)** |
| **F-02 (R-02)** | IDOR on Peer Payslip Endpoint | VULNERABLE: Employee #1 requested /salary/2 and received Bob's net_pay [92000.0] | MITIGATED: Employee #1 blocked from /salary/2 (HTTP 403: Forbidden: You cannot view compensation for another employee) | **Closed (Verified)** |
| **F-03 (R-03)** | Hardcoded Secrets & Session Posture | VULNERABLE: Static fallback secret key in source & missing HttpOnly/SameSite cookie flags | MITIGATED: Env-enforced secret key + HttpOnly/Secure/SameSite=Strict cookies verified | **Closed (Verified)** |
| **F-04 (R-04)** | Unrestricted Bulk Payroll Export | VULNERABLE: Single user exported 5,000 payroll rows with zero dual approval or rate limit | MITIGATED: Blocked unapproved export (HTTP 403); allowed only with SoD token (HTTP 200) + Nginx 10r/s limit | **Closed (Verified)** |
| **F-05 (R-05)** | XSS & Missing Security Headers | VULNERABLE: Unescaped <script> tag reflected in /profile & CSP/X-Frame-Options missing | MITIGATED: HTML-escaped output (<div class='bio'>&lt;script&gt;alert(1)&lt;/script&gt;</div>) + CSP & X-Frame-Options: DENY enforced | **Closed (Verified)** |

## Remaining / Residual Risks (Stated Honestly)

1. **R-06 (Credential Stuffing / Password Spraying ? High, Score 12):** Account lockout policy and SIEM detection rules are active, but hardware FIDO2/WebAuthn MFA is not yet enforced in the local Flask demo stub.
2. **R-14 (Third-Party Dependency Drift ? Medium, Score 6):** `requirements.txt` is pinned, but automated Dependabot/Renovate PRs require continuous CI maintenance post-handoff.
3. **R-16 (Cloud Regional Outage ? Low, Score 4):** Transferred via multi-AZ hosting SLA; untested in local single-node lab environment.
