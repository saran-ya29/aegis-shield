# Aegis Shield — Top 5 Risks Executive Summary

**Prepared for:** Zenith Nova Technologies Leadership  
**System:** Aura Workforce HR & Payroll Platform  
**Source:** `phase-4/docs/risk_register.xlsx`

---

## 1. Top Five Prioritized Risks

| Rank | Risk ID | Risk Description | L × I | Score & Rating | Treatment & Owner | What Would Change the Rating? |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **1** | **R-01** | **SQL Injection in Employee/Payroll Lookup Queries** allowing unauthenticated or low-privilege database extraction. | 5 × 5 | **25 (Critical)** | **Mitigate** — Lead Backend Engineer (Due: `2026-11-24`) | **Lower:** Replacing all dynamic SQL string formatting with parameterized ORM/prepared statements and verifying via regression tests (`L: 5 -> 1`, Score `5 / Medium`). **Raise:** Already at maximum ceiling (`25`). |
| **2** | **R-02** | **Broken Object Level Authorization (IDOR)** allowing an employee to view peer payslips and bank accounts by changing record IDs. | 4 × 5 | **20 (Critical)** | **Mitigate** — Application Security Lead (Due: `2026-11-25`) | **Lower:** Enforcing server-side object ownership checks tied to the authenticated session JWT and passing automated IDOR integration tests (`L: 4 -> 1`, Score `5 / Medium`). **Raise:** Exposing the payroll API externally without WAF/rate-limiting (`L: 4 -> 5`, Score `25`). |
| **3** | **R-03** | **Hardcoded Cryptographic or API Secrets in Git History** exposing Fernet master keys or DB credentials. | 4 × 5 | **20 (Critical)** | **Mitigate** — DevSecOps Engineer (Due: `2026-11-24`) | **Lower:** Rotating all exposed keys, purging Git history, migrating secrets to a dedicated KMS/Vault, and enforcing Gitleaks pre-commit hooks (`L: 4 -> 1`, Score `5 / Medium`). **Raise:** Making the repository public before rotating compromised keys (`L: 4 -> 5`, Score `25`). |
| **4** | **R-04** | **Insider Abuse or Unauthorized Bulk Export of Payroll Records** by a privileged HR or IT operator. | 3 × 5 | **15 (Critical)** | **Mitigate** — HR Systems Owner (Due: `2026-11-28`) | **Lower:** Enforcing two-person approval (Separation of Duties) on bulk CSV/PDF exports and real-time SIEM alerting (`L: 3 -> 1`, Score `5 / Medium`). **Raise:** Onboarding temporary contractors with shared HR admin credentials (`L: 3 -> 4`, Score `20`). |
| **5** | **R-05** | **Stored/Reflected Cross-Site Scripting (XSS)** enabling session token theft from HR administrators. | 5 × 3 | **15 (Critical)** | **Mitigate** — Frontend Tech Lead (Due: `2026-11-27`) | **Lower:** Applying strict context-aware HTML output encoding, `HttpOnly` session cookies, and a strict Content Security Policy (`L: 5 -> 1`, Score `3 / Low`). **Raise:** Storing session tokens in `localStorage` accessible to JavaScript (`I: 3 -> 5`, Score `25`). |

---

## 2. Tie-Breaker Decision Framework (Equal Risk Scores)

In our register, **`R-02` (IDOR) and `R-03` (Hardcoded Secrets)** both score **20**, and **`R-04` (Insider Bulk Export) and `R-05` (XSS)** both score **15**. When two risks share an identical numerical score, we prioritize treatment using four tie-breaking criteria in order:

1. **Impact-First Weighting (Worst-Case Blast Radius):** A risk with `Impact = 5` (`R-04`, full payroll breach affecting all employees) takes precedence over `Impact = 3` (`R-05`, single-session compromise) even when both equal 15, because catastrophic confidentiality breaches trigger statutory penalties under India's DPDP Act 2023 and CERT-In reporting mandates.
2. **Active Exploitability & Exposure Window:** Between `R-03` (score 20) and `R-02` (score 20), `R-03` is treated first (`2026-11-24` vs. `2026-11-25`) because leaked secrets in version control require zero application interaction to exploit once accessed, whereas IDOR requires authenticated session access.
3. **Control Dependency (Upstream Blocker):** If fixing Risk A is a prerequisite for Risk B's control to hold (for example, securing the Fernet master key in `R-03` before encrypted payroll records in `R-02`/`R-04` can be trusted), the upstream dependency goes first.
4. **Remediation Velocity ("Quick Wins"):** When impact and exposure are equal, fixes that can be deployed in hours (e.g., revoking/rotating a key or adding an `HttpOnly` flag) are executed immediately to shrink the attack surface while deeper architectural refactors proceed in parallel.
