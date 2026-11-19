# Prioritized Risk Register & Compliance Mapping

## Top 10 Prioritized Risks (`Likelihood × Impact`)

| Risk ID | Risk Scenario | Asset | L | I | Score | Rating | Treatment | Owner | Due Date |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **R-01** | SQL injection in employee/payroll lookup queries | PostgreSQL DB | 5 | 5 | **25** | Critical | Mitigate | Lead Backend Engineer | 2026-11-24 |
| **R-02** | IDOR exposing peer payslips and bank details | Payroll PII Records | 4 | 5 | **20** | Critical | Mitigate | AppSec Lead | 2026-11-25 |
| **R-03** | Hardcoded cryptographic/API secrets in Git history | Repo & KMS Keys | 4 | 5 | **20** | Critical | Mitigate | DevSecOps Engineer | 2026-11-24 |
| **R-04** | Insider abuse or unauthorized bulk export of payroll | Payroll Export Module | 3 | 5 | **15** | Critical | Mitigate | HR Systems Owner | 2026-11-28 |
| **R-05** | Stored/Reflected XSS hijacking HR admin sessions | Web Portal | 5 | 3 | **15** | Critical | Mitigate | Frontend Tech Lead | 2026-11-27 |
| **R-06** | Credential brute-force against privileged HR accounts | IAM Service | 4 | 3 | **12** | High | Mitigate | IAM Administrator | 2026-11-30 |
| **R-07** | Tampering or deletion of historical payroll audit trails | Audit Vault DB | 2 | 5 | **10** | High | Mitigated | Security Eng. Lead | 2026-11-26 |
| **R-08** | Plaintext exposure of salaries/bank numbers in backups | Compensation Tables | 2 | 5 | **10** | High | Mitigated | Database Admin | 2026-11-26 |
| **R-09** | Missing CSP, HSTS, and X-Frame-Options headers | Web Reverse Proxy | 4 | 2 | **8** | Medium | Mitigate | Platform Infra Lead | 2026-12-02 |
| **R-10** | Delayed breach notification violating CERT-In 6h rule | IR Operations | 2 | 4 | **8** | Medium | Mitigated | CISO / IR Commander | 2026-12-01 |

### Risk Register Evidence Snapshot
![Scored Risk Register](assets/day16-risk-register.png)

---

## Compliance Mapping Overview (ISO/IEC 27001:2022 & DPDP Act 2023)

> **Disclaimer:** Educational mapping only — not formal legal advice.

* **Access Control & Segregation of Duties (`ISO 5.15`, `5.3` | `DPDP Sec. 8(5)`):** Enforced via 4-role RBAC matrix (`Employee`, `Manager`, `HR Admin`, `Security Auditor`).
* **Cryptography & Data Masking (`ISO 8.24`, `8.11` | `DPDP Sec. 6 & 8(5)`):** Field-level Fernet encryption and role-conditioned masking for salary and bank fields.
* **Tamper-Evident Logging & Monitoring (`ISO 8.15`, `8.16` | `DPDP Sec. 8(1) & 8(6)`):** Forward SHA-256 hash-chained audit vault paired with multi-source SIEM correlation.
* **Incident Response & Breach Notification (`ISO 5.24–5.26` | `CERT-In 6h / DPDP Sec. 8(6)`):** Documented IR playbooks validated via tabletop simulation.
