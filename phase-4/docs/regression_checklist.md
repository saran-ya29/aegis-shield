# Task 18 ? Security Regression Checklist & Change Trade-Off Framework

## 1. Pre-Release Security Regression Checklist (CI/CD Gate)

Every pull request or release candidate for **Aura Workforce** must pass these controls before deployment:

- [ ] **SQL Injection (`F-01` / `R-01`):** Zero string interpolation (`f""`, `%`, `+`) in database query statements; Semgrep SAST SQLi ruleset passes with 0 findings; `test_validation.py` SQLi payload test returns `HTTP 401`.
- [ ] **Authorization & IDOR (`F-02` / `R-02`):** Every endpoint accepting an object identifier (`emp_id`, `payslip_id`) enforces server-side session ownership or explicit `HR`/`Admin` RBAC verification (`test_rbac.py` passes 100%).
- [ ] **Secrets & Session Hygiene (`F-03` / `R-03`):** Gitleaks scan returns 0 secrets across commit diff; `FLASK_SECRET_KEY` is loaded strictly from environment/KMS; cookies enforce `HttpOnly`, `Secure`, and `SameSite=Strict`.
- [ ] **Bulk Export & Rate Limits (`F-04` / `R-04`):** `/export/payroll` rejects requests lacking a valid `SOD-APPROVED-*` dual-control token (`HTTP 403`); Nginx `limit_req_zone` enforces login (`5r/m`) and API (`10r/s`) ceilings.
- [ ] **XSS & Perimeter Headers (`F-05` / `R-05`):** All user-controlled text rendered in HTML passes context-aware escaping (`html.escape` / Jinja2 autoescape); HTTP responses include `Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Strict-Transport-Security`.

---

## 2. Decision Framework: When a Security Fix Breaks a Required Business Feature

**Scenario:** Enforcing a strict Content Security Policy (`script-src 'self'`) or strict bulk-export batch limits breaks a legitimate HR payroll export or legacy reporting widget needed for month-end salary processing.

**Structured 4-Step Engineering & Risk Decision:**
1. **Verify & Reproduce the Exact Breakage:** Isolate the specific control causing the failure (e.g., an inline script hash blocked by CSP or a batch size threshold too low for month-end payroll) rather than disabling the entire security control.
2. **Design a Targeted, Scoped Compensating Control:** Replace the blunt block with a narrower safe mechanism?for example, using cryptographic **CSP nonces/hashes** for the specific required script instead of `unsafe-inline`, or allowing larger payroll batches only when paired with **two-person Separation of Duties (SoD) approval** and mandatory SIEM alerting.
3. **Time-Boxed Risk Exception (If Immediate Hotfix Is Impossible):** If a critical payroll deadline is hours away and a code refactor cannot be safely tested in time, grant a **formal, time-boxed exception** (e.g., 7 days) signed off by the Risk Owner and CISO, paired with heightened SOC monitoring on that endpoint.
4. **Prevent Regression:** Add an integration test covering both the legitimate HR workflow and the exploit attempt so future releases preserve both availability and security.
