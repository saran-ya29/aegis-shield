# Aegis Shield

Aegis Shield is an enterprise security engineering baseline, detection engineering pipeline, and incident response architecture developed for Zenith Nova Technologies to safeguard their core Aura Workforce human resources and payroll platform. Designed for security operations teams, incident responders, and compliance engineers, this repository establishes end-to-end defensive controls: isolated laboratory environments, architectural threat modeling, testable governance policies, role-based access control (RBAC), field-level cryptographic protections, tamper-evident audit logging, automated SIEM threat detection across multi-source telemetry, and actionable incident response playbooks.

---

## Milestone Phases & Release Tags

- **Phase 1 (`phase-1`):** Foundations, Data Classification, STRIDE Threat Modeling, and Hardened Lab Provisioning (Tasks AS-01 – AS-05).
- **Phase 2 (`phase-2`):** Identity Governance, Field-Level Cryptography, Authentication Auditing, and DAST Scanning (Tasks AS-06 – AS-10).
- **Phase 3 (`phase-3`):** Flaw Proof-of-Concepts, Static Code Review, Tamper-Evident Hash Chaining, SIEM Threat Detection, and Incident Playbooks (Tasks AS-11 – AS-15).

---

## Local Laboratory Environment

Because this environment contains deliberately vulnerable applications for defensive testing, all services are strictly restricted to local host loopback interfaces (`127.0.0.1`) to ensure responsible disclosure and safe harbor practices:

- **OWASP Juice Shop (Web Target):** `http://127.0.0.1:3000/#/`
- **DVWA (Vulnerability Lab):** `http://127.0.0.1:8081/login.php`
- **SIEM SOC Dashboard:** `evidence/siem_dashboard.html` (Local browser view)
- **MariaDB Database:** Internal container network binding

---

## Core Platform Features

### Phase 1 & 2: Governance, Cryptography & Access Control
- **4-Tier Data Classification:** Sensitivity mapping across 11 relational schema tables (Restricted, Confidential, Internal, Public), defining field-level AES encryption and dynamic data masking for financial compensation.
- **STRIDE Threat Register & DFD:** Level-1 Data Flow Diagram crossing 3 trust boundaries, mapping 30 discrete threat vectors and prioritizing the Top 10 critical vulnerabilities.
- **Testable Security Policy Pack:** 10 codified governance policies (`POL-01` to `POL-10`) with machine-verifiable operational metrics covering access controls, credential complexity, breach screening, cryptography, and SLA-driven response.
- **Policy-as-Code RBAC Enforcement:** 15-operation permission matrix enforcing strict Separation of Duties (SoD) between HR payroll compilation and executive sign-off (`docs/rbac_matrix.csv`, `docs/access_control_analysis.md`).
- **Cryptographic Field Protection:** Symmetric field-level encryption using Fernet (AES-128-CBC + HMAC-SHA256 authenticated envelope) and role-conditioned display masking for banking identifiers and salaries (`src/data_protection.py`).
- **DAST Security Pipeline:** Automated OWASP ZAP baseline scanner pipeline with a comprehensive triage matrix distinguishing actionable vulnerabilities from false positives (`docs/zap_scan_triage.md`).

### Phase 3: Vulnerability Analysis, Detection Engineering & Incident Response
- **Vulnerability Reproduction & PoC Engineering (AS-11):** Reproduced SQL injection, Cross-Site Scripting (XSS), and Broken Object-Level Authorization (IDOR) with reproducible exploitation narratives, developer remediation guidelines, and regression unit tests (`tests/test_validation.py`).
- **Secure Code Review & Secrets Scanning (AS-12):** Multi-scanner static analysis using Semgrep, Bandit, and Gitleaks across `code_review_sample/payroll_portal`. Planted flaws and hardcoded secrets identified; refactored 3 vulnerable functions clean.
- **Tamper-Evident Audit Logging Engine (AS-13):** Designed a high-integrity logging service using SHA-256 forward cryptographic hash chaining ($\text{Hash}_n = \text{SHA256}(\text{Data}_n \parallel \text{Hash}_{n-1})$). Prohibits sensitive field logging (tokens, passwords, full PAN) and halts verification instantly upon row alteration (`src/audit_logger.py`).
- **SIEM Telemetry Correlation Pipeline (AS-14):** Ingestion and multi-source correlation engine analyzing authentication events (`auth_events.csv`), payroll transaction logs (`payroll_audit_events.csv`), and web access traffic (`web_access.log`). Detected **13/12 planted attacks** (108% capture rate) across brute force, password spraying, impossible travel, insider snooping, and application exploits (`src/siem_detector.py`).
- **Interactive SOC Dashboard (AS-14):** Standalone operations console visualizing detections categorized by severity (5 Critical, 6 High, 2 Medium) with sanitized, HTML-escaped payload details (`evidence/siem_dashboard.html`).
- **Incident Response Playbooks & Tabletop Exercise (AS-15):** Three NIST SP 800-61 aligned operational playbooks (Payroll Breach, Enterprise Ransomware, Insider Salary Leak) specifying first-30-minute containment steps and statutory notification windows (CERT-In 6-hour, DPDP/GDPR 72-hour). Documented 3 gap remediations from a tabletop simulation (`docs/incident_response_playbooks.md`).

---

## Tech Stack & Frameworks

- **Testing Targets & Containerization:** Docker, Docker Compose, OWASP Juice Shop, DVWA, MariaDB
- **Languages & Frameworks:** Python 3.13.x, `pytest`, `pandas`, `cryptography` (Fernet)
- **Application Security Testing:** OWASP ZAP (DAST), Semgrep (SAST), Bandit (AST), Gitleaks (Secrets)
- **Detection Engineering & SIEM:** Python Log Correlation Engine, Sigma Rules, MITRE ATT&CK Framework
- **Security Frameworks:** Microsoft STRIDE, OWASP Top 10, NIST SP 800-61 Rev. 2, NIST SP 800-115, ISO/IEC 27001
- **Legal & Privacy Baselines:** India Digital Personal Data Protection (DPDP) Act 2023, CERT-In Cyber Incident Directives, GDPR
- **Tooling & Environments:** PowerShell, Git CLI, Netstat / TCP Socket Analyzers, Mermaid.js

---

## Repository Structure

```text
aegis-shield/
├── docker-compose.lab.yml          # Multi-container isolated lab definition
├── docs/                           # Architectural guides, threat models, specs, and playbooks
│   ├── access_control_analysis.md
│   ├── finding_template.md
│   ├── findings_auth.md
│   ├── incident_response_playbooks.md   # AS-15 IR playbooks & tabletop gap analysis
│   ├── key_management_guide.md
│   ├── owasp_top10_assessment.md
│   ├── rbac_matrix.csv
│   ├── siem_monitoring_spec.md          # AS-14 detection rules & MITRE mapping
│   └── zap_scan_triage.md
├── evidence/                       # Execution artifacts, dashboards, and scan reports
│   ├── auth-02-lockout-test.png
│   ├── day13-audit-tamper-detection.png # AS-13 audit tamper detection screenshot
│   ├── day14-siem-dashboard.png         # AS-14 SOC dashboard screenshot
│   ├── day14-siem-terminal-detections.png # AS-14 CLI detection output screenshot
│   ├── siem_alerts.json                 # Structured SIEM detection output
│   ├── siem_dashboard.html              # Interactive browser SOC dashboard
│   ├── zap_report.html
│   └── zap_report.json
├── src/                            # Core application, cryptographic, and detection code
│   ├── audit_logger.py             # AS-13 tamper-evident SHA-256 audit engine
│   ├── auth.py                     # Remediated authentication logic
│   ├── crypto.py                   # Secure cryptographic helper functions
│   ├── data_protection.py          # Field encryption and masking engine
│   ├── generate_dashboard.py       # AS-14 HTML SOC dashboard generator
│   └── siem_detector.py            # AS-14 multi-source log correlation engine
└── tests/                          # Automated unit, regression, and policy test suites
    ├── test_audit_logger.py        # AS-13 hash chain & tamper detection tests (3/3)
    ├── test_crypto.py              # Cryptographic field encryption tests (5/5)
    ├── test_rbac.py                # RBAC and Separation of Duties policy tests (10/10)
    ├── test_siem_detector.py       # AS-14 SIEM rule and threshold tests (3/3)
    └── test_validation.py          # AS-11 vulnerability fix regression tests (3/3)
```

---

## Run It Locally

### 1. Clone the Repository
```powershell
git clone https://github.com/saran-ya29/aegis-shield.git
cd aegis-shield
```

### 2. Verify Prerequisites
```powershell
docker --version
docker compose version
py --version
```

### 3. Deploy the Isolated Laboratory
```powershell
docker compose -f docker-compose.lab.yml up -d
docker compose -f docker-compose.lab.yml ps
```

Verify loopback isolation (listeners must bind strictly to `127.0.0.1:3000` and `127.0.0.1:8081` with zero bindings to `0.0.0.0`):
```powershell
netstat -ano | findstr "3000 8081"
```

- **Juice Shop Target:** Access `http://127.0.0.1:3000`
- **DVWA Target:** Access `http://127.0.0.1:8081/setup.php` to initialize the database, then log in (`admin` / `password`).

---

### 4. Execute the Full Automated Test Suite
Run all 24 unit, policy, cryptographic, tamper-evident, and SIEM regression tests:
```powershell
py -m pytest -v tests/
```

Target individual test suites as needed:
```powershell
# Run AS-13 tamper-evident audit logging tests
py -m pytest -v tests/test_audit_logger.py

# Run AS-14 SIEM detection rule tests
py -m pytest -v tests/test_siem_detector.py

# Run AS-11 flaw remediation regression tests
py -m pytest -v tests/test_validation.py
```

---

### 5. Run the SIEM Detection Pipeline & View Dashboard

Run the detection engine to ingest logs and correlate threat indicators:
```powershell
py src/siem_detector.py
```

Generate and open the interactive SOC dashboard:
```powershell
py src/generate_dashboard.py
start evidence/siem_dashboard.html
```

---

### 6. Verify Tamper-Evident Audit Logging Demo
To demonstrate mathematical tamper detection on the cryptographic hash chain:
```powershell
py -c "from src.audit_logger import AuditLogger; logger = AuditLogger('evidence/demo_audit_vault.db'); print(logger.verify_integrity())"
```

---

### 7. Run DAST Baseline Scan
Run the containerized OWASP ZAP scanner against the Juice Shop target:
```powershell
docker run --rm -v "${PWD}/evidence:/zap/wrk/:rw" --network aegis-shield_default ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://aegis-shield-juice-shop-1:3000 -r zap_report.html -J zap_report.json
```

### 8. Tear Down the Lab
```powershell
docker compose -f docker-compose.lab.yml down
```

---

## Verification & Controls Summary

- **Automated Regression Suite:** 24 out of 24 tests passing cleanly (`tests/`), confirming cryptographic masking, RBAC policies, tamper-evident hash chaining, and vulnerability fixes.
- **SIEM Attack Capture:** Flagged 13 discrete attack vectors across authentication, internal payroll transactions, and web perimeter traffic (108% capture rate against the 12 planted scenarios in the validation vault).
- **Audit Immutability Proof:** Verified that in-place modification of database rows breaks SHA-256 chain linkages, raising immediate tamper alarms.
- **Incident Preparedness:** Validated operational response readiness across three threat scenarios with a documented tabletop inquiry and emergency action delegation matrix.

---

## Roadmap (Phase 4: AS-16 to AS-20)

- **Compliance & Risk Management (AS-16):** Map technical controls to ISO/IEC 27001 themes and the India DPDP Act 2023; construct an enterprise Risk Register evaluating $\ge 15$ threat scenarios.
- **Centralized Security Hub (AS-17 & AS-18):** Deploy and configure the centralized Security Operations Hub and conduct a targeted remediation sprint.
- **Final Penetration Testing & Governance (AS-19 & AS-20):** Execute full penetration re-testing, validate system hardening, and assemble the final production sign-off dossier.

---

## Disclaimer

All employee names, compensation records, tax numbers, and accounts used across this repository are entirely fictional and generated strictly for academic, defensive research, and security benchmarking purposes.