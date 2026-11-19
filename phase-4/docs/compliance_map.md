# Aegis Shield — Security & Privacy Compliance Map

> **Disclaimer:** This compliance mapping is created strictly as a cybersecurity engineering **learning exercise** for the Zenith Nova Technologies Aura Workforce simulation. It does **not** constitute formal legal, regulatory, or compliance advice.

---

## Control Mapping Matrix (14 Controls)

| Control ID | Aegis Shield Control (Phase) | ISO/IEC 27001:2022 Theme & Control | Privacy Principle (India DPDP Act 2023 / GDPR) | Evidence Artifact |
| :--- | :--- | :--- | :--- | :--- |
| **CTL-01** | **4-Tier Data Classification Schema** (Phase 1) | Organizational (`5.12` Classification of information) | **Data Minimization & Purpose Limitation** (DPDP Sec. 4 & 6; GDPR Art. 5(1)(b)-(c)) | `phase-1/docs/Aegis_Data_Classification_Worksheet.xlsx` |
| **CTL-02** | **Personal Data Boundary & DFD** (Phase 1) | Organizational (`5.14` Information transfer) | **Lawful Processing & Cross-Border Boundaries** (DPDP Sec. 16; GDPR Art. 44) | `phase-1/docs/personal_data_boundary.md` |
| **CTL-03** | **Security Policy Pack (`POL-01` to `POL-10`)** (Phase 1) | Organizational (`5.1` Policies for information security) | **Accountability & Governance** (DPDP Sec. 8(1); GDPR Art. 5(2)) | `phase-1/docs/policies/policy_pack.md` |
| **CTL-04** | **4-Role RBAC & Separation of Duties** (Phase 2) | Organizational (`5.15` Access control; `5.3` Segregation of duties) | **Storage & Access Limitation / Confidentiality** (DPDP Sec. 8(5); GDPR Art. 5(1)(f)) | `phase-2/docs/rbac_matrix.csv`, `test_rbac.py` |
| **CTL-05** | **Fernet Symmetric Field-Level Encryption** (Phase 2) | Technological (`8.24` Use of cryptography) | **Security Safeguards Against Data Breach** (DPDP Sec. 8(5); GDPR Art. 32(1)(a)) | `phase-2/src/data_protection.py`, `test_crypto.py` |
| **CTL-06** | **Role-Conditioned Salary & Bank Masking** (Phase 2) | Technological (`8.11` Data masking) | **Data Minimization & Need-to-Know Exposure** (DPDP Sec. 6; GDPR Art. 25) | `phase-2/src/data_protection.py` |
| **CTL-07** | **Cryptographic Key Lifecycle Standard** (Phase 2) | Technological (`8.24` Key management) | **Integrity & Confidentiality of Safeguards** (DPDP Sec. 8(5); GDPR Art. 32) | `phase-2/docs/key_management_guide.md` |
| **CTL-08** | **Authentication Lockout & Password Posture** (Phase 2) | Organizational (`5.17` Authentication information) | **Unauthorized Access Prevention** (DPDP Sec. 8(5); GDPR Art. 32(1)(b)) | `phase-2/docs/findings_auth.md` |
| **CTL-09** | **Automated OWASP ZAP DAST Baseline** (Phase 2) | Technological (`8.8` Management of technical vulnerabilities) | **Proactive Risk Assessment & Privacy by Design** (GDPR Art. 25 & 35) | `phase-2/docs/zap_scan_triage.md` |
| **CTL-10** | **Input Sanitization & Parameterized Queries** (Phase 3) | Technological (`8.26` Application security requirements; `8.28` Secure coding) | **Data Accuracy & Protection Against Exfiltration** (DPDP Sec. 8(3) & 8(5); GDPR Art. 5(1)(d)) | `phase-3/docs/vulnerability_reproduction.md`, `test_validation.py` |
| **CTL-11** | **SAST & Secrets Scanning (Bandit/Semgrep/Gitleaks)** (Phase 3) | Technological (`8.25` Secure development life cycle) | **Security by Design & Default** (GDPR Art. 25) | `phase-3/docs/code_review_report.md` |
| **CTL-12** | **SHA-256 Forward Hash-Chained Audit Vault** (Phase 3) | Technological (`8.15` Logging; `8.17` Clock synchronization) | **Demonstrable Accountability & Non-Repudiation** (DPDP Sec. 8(1); GDPR Art. 5(2)) | `phase-3/src/audit_logger.py`, `test_audit_logger.py` |
| **CTL-13** | **Multi-Source SIEM Correlation & SOC Dashboard** (Phase 3) | Technological (`8.16` Monitoring activities) | **Timely Breach Detection** (DPDP Sec. 8(6); GDPR Art. 33) | `phase-3/src/siem_detector.py`, `siem_dashboard.html` |
| **CTL-14** | **Incident Response Playbooks & Tabletop Drill** (Phase 3) | Organizational (`5.24`–`5.26` Information security incident management) | **Mandatory Breach Notification (CERT-In 6h / DPDP Board)** (DPDP Sec. 8(6); GDPR Art. 33–34) | `phase-3/docs/incident_response_playbooks.md` |
