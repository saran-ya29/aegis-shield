# Security Monitoring & SIEM Detection Evidence

## Detection Engineering Architecture

The Aegis Shield SIEM correlation engine (`phase-3/src/siem_detector.py`) ingests normalized telemetry across three log streams:
1. **Web Access Logs:** Detects SQL injection probes, XSS payloads, directory traversal, and high-rate scraping.
2. **Authentication Logs:** Flags brute-force bursts, password spraying across multiple accounts, and impossible-travel anomalies.
3. **Payroll Application & Audit Logs:** Alerts on bulk payslip exports, off-hours salary modifications, and hash-chain verification failures.

---

## Detection Rules & Validation Results

| Rule ID | Detection Rule Name | Log Source | Severity | Validation Result |
| :--- | :--- | :--- | :---: | :---: |
| **DET-01** | SQL Injection Signature & Error Spike | Web Access | Critical | Triggered & Verified |
| **DET-02** | Cross-Site Scripting (XSS) Payload Pattern | Web Access | High | Triggered & Verified |
| **DET-03** | Sequential IDOR Payslip Enumeration | Web + App | Critical | Triggered & Verified |
| **DET-04** | Brute-Force Login Burst (>5 failures / 2m) | Auth Logs | High | Triggered & Verified |
| **DET-05** | Distributed Password Spraying | Auth Logs | High | Triggered & Verified |
| **DET-06** | Privilege Escalation Attempt (Role Tamper) | App + Audit | Critical | Triggered & Verified |
| **DET-07** | Bulk Payroll Export Anomaly (>25 records) | Payroll App | Critical | Triggered & Verified |
| **DET-08** | Off-Hours Salary / Bank Account Modification | Audit Vault | High | Triggered & Verified |
| **DET-09** | Audit Log Hash-Chain Tamper Detection | Audit Vault | Critical | Triggered & Verified |

* **Benchmark Accuracy:** 13/13 planted attack scenarios detected with zero audit chain false negatives (`phase-3/tests/test_siem.py`).
* **Regression Status:** 24/24 unit and integration tests passing across RBAC, cryptography, audit logging, and SIEM modules.
