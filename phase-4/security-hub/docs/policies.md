# Security Policies & Incident Response Playbooks

## Governance Policy Pack (`POL-01` to `POL-10`)

| Policy ID | Policy Title | Core Control Standard | Phase 1 Artifact |
| :--- | :--- | :--- | :--- |
| **POL-01** | Data Classification & Handling | 4-tier sensitivity classification (`Public`, `Internal`, `Confidential`, `Restricted PII`) | `phase-1/docs/policies/policy_pack.md` |
| **POL-02** | Access Control & Least Privilege | Deny-by-default RBAC with mandatory Separation of Duties (SoD) | `phase-2/docs/rbac_matrix.csv` |
| **POL-03** | Authentication & Password Standard | Minimum complexity, MFA for privileged roles, automated lockout thresholds | `phase-2/docs/findings_auth.md` |
| **POL-04** | Session Management Standard | `HttpOnly`, `Secure`, `SameSite=Strict` cookies and idle session timeouts | `phase-2/docs/zap_scan_triage.md` |
| **POL-05** | Data Masking & Minimization | Masked bank/salary views for non-authorized roles | `phase-2/src/data_protection.py` |
| **POL-06** | Cryptographic Key Management | Env/KMS-backed Fernet keys; zero secrets permitted in Git history | `phase-2/docs/key_management_guide.md` |
| **POL-07** | Secure Coding & SDLC Review | Mandatory parameterized queries, SAST (Bandit/Semgrep), and Gitleaks checks | `phase-3/docs/code_review_report.md` |
| **POL-08** | Audit Logging & Integrity | Immutable SHA-256 hash-chained logging for all payroll state changes | `phase-3/src/audit_logger.py` |
| **POL-09** | Lab & Network Isolation | Loopback-only (`127.0.0.1`) container binding; zero public exposure of lab apps | `phase-1/lab/docker-compose.yml` |
| **POL-10** | Incident Notification & Escalation | Internal triage SLA and regulatory breach escalation workflows | `phase-3/docs/incident_response_playbooks.md` |

---

## Incident Response Playbooks

1. **PB-01: Unauthorized Payroll Data Exposure / Exfiltration** — Immediate session revocation, API key rotation, audit hash chain verification, and containment.
2. **PB-02: Ransomware / Host Integrity Compromise** — Network isolation, immutable backup restoration, and forensic timeline reconstruction.
3. **PB-03: Privileged Insider Abuse** — Access suspension, HR/Legal escalation, and cryptographic audit log preservation.
