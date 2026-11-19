# Security Findings & Remediation Tracker

!!! info "Safe Disclosure"
    Technical descriptions summarize root causes and defensive fixes without publishing weaponized exploit strings.

| Finding ID | Vulnerability Title | Severity | Linked Risk | Current Status | Verification Artifact |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **F-01** | Unparameterized SQL Queries in Employee Lookup | **Critical** | R-01 | In Remediation (Sprint 18) | `phase-3/docs/vulnerability_reproduction.md` |
| **F-02** | Broken Object Level Authorization (IDOR) on Payslip Endpoint | **Critical** | R-02 | In Remediation (Sprint 18) | `phase-2/docs/rbac_matrix.csv` |
| **F-03** | Hardcoded Secrets Detected in Legacy Commit History | **Critical** | R-03 | In Remediation (Sprint 18) | `phase-3/docs/code_review_report.md` |
| **F-04** | Unrestricted Bulk Payroll Export Without Dual Approval | **High** | R-04 | In Remediation (Sprint 18) | `phase-3/docs/incident_response_playbooks.md` |
| **F-05** | Stored/Reflected XSS in Employee Profile Rendering | **High** | R-05 | In Remediation (Sprint 18) | `phase-3/tests/test_validation.py` |
| **F-06** | Missing Reverse Proxy Security Headers (CSP, HSTS, X-Frame) | **Medium** | R-09 | Open (Scheduled) | `phase-2/docs/zap_scan_triage.md` |
| **F-07** | Plaintext Storage of Salary & Bank Columns (Resolved) | **High** | R-08 | **Mitigated** | `phase-2/src/data_protection.py` (Fernet AES-128) |
| **F-08** | Mutable Payroll Audit Logs Without Integrity Chaining (Resolved) | **High** | R-07 | **Mitigated** | `phase-3/src/audit_logger.py` (SHA-256 chain) |
