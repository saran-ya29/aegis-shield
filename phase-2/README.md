# Aegis Shield

Aegis Shield is an enterprise security engineering baseline and defensive governance architecture developed for Zenith Nova Technologies to safeguard their core Aura Workforce human resources and payroll platform. Designed for internal security teams, compliance officers, and platform engineers, this project establishes rigorous data protection standards, threat modeling frameworks, verifiable policy controls, isolated local laboratory infrastructure, cryptographic field protections, and least-privilege Role-Based Access Control (RBAC) to protect sensitive employee records and financial compensation transactions from unauthorized disclosure and tampering.

---

## Local Laboratory Environment

Because this environment contains deliberately vulnerable applications for defensive testing, the services are intentionally not deployed to the public internet to comply with responsible disclosure and safe harbor practices.

The lab is provisioned locally and restricted strictly to host loopback interfaces (`127.0.0.1`):
* **OWASP Juice Shop (Web Target):** `http://127.0.0.1:3000/#/`
* **DVWA (Vulnerability Lab):** `http://127.0.0.1:8081/login.php`
* **MariaDB Database:** Internal container network binding

---

## Features

* **4-Tier Data Classification:** Comprehensive sensitivity mapping across 11 relational schema tables (Restricted, Confidential, Internal, Public), defining field-level AES encryption and dynamic data masking for financial compensation.
* **STRIDE Threat Register & DFD:** Architectural Level-1 Data Flow Diagram crossing 3 distinct trust boundaries, mapping 30 discrete threat vectors and prioritizing Top 10 critical vulnerabilities.
* **Testable Security Policy Pack:** 10 codified governance policies (`POL-01` through `POL-10`) with machine-verifiable operational metrics covering access control, credential complexity, breach screening, cryptography, and incident response SLAs.
* **Hardened Local Laboratory:** Multi-container testing environment configured via Docker Compose, isolated strictly to loopback (`127.0.0.1`) to prevent subnet exposure.
* **Policy-as-Code RBAC Enforcement:** 15-operation permission matrix enforcing strict Separation of Duties (SoD) between HR payroll generation and executive sign-off (`docs/rbac_matrix.csv`, `docs/access_control_analysis.md`).
* **Cryptographic Data Protection:** Symmetric field-level encryption using Fernet (AES-128-CBC + HMAC-SHA256 authenticated envelope) and role-conditioned display masking for banking identifiers and salaries (`src/data_protection.py`).
* **Key Lifecycle Management Architecture:** Key management reference guide detailing rotation workflows, split knowledge, envelope encryption, and KMS key hierarchies (`docs/key_management_guide.md`).
* **Automated Security Test Suite:** Regression test suite validating access control policies, SoD compliance, tamper detection, and cryptographic integrity via `pytest`.
* **Dynamic Application Security Testing (DAST):** Automated OWASP ZAP baseline scanning pipeline and risk triage matrix distinguishing actionable vulnerabilities from false positives (`docs/zap_scan_triage.md`).

---

## Tech Stack

* **Containerization & Orchestration:** Docker, Docker Compose
* **Testing Targets & Databases:** OWASP Juice Shop, Damn Vulnerable Web Application (DVWA), MariaDB
* **Cryptography & Testing:** Python 3.x, `pytest`, `cryptography` (Fernet)
* **Dynamic Analysis (DAST):** OWASP ZAP Core Engine
* **Security & Modeling Frameworks:** Microsoft STRIDE, OWASP Top 10, NIST SP 800-115, Role-Based Access Control (RBAC)
* **Scripting & Tooling:** Windows PowerShell, Git CLI, Netstat / TCP Socket Analyzers
* **Documentation & Data Schemas:** Markdown, CSV, Mermaid.js Architecture Diagrams

---

## Repository Structure

```text
aegis-shield/
├── docker-compose.lab.yml     # Multi-container isolated lab definition
├── docs/                      # Architectural guides, threat registers, and triage reports
│   ├── access_control_analysis.md
│   ├── finding_template.md
│   ├── findings_auth.md
│   ├── key_management_guide.md
│   ├── owasp_top10_assessment.md
│   ├── rbac_matrix.csv
│   └── zap_scan_triage.md
├── evidence/                  # Scan outputs and execution artifacts
│   ├── zap_report.html
│   └── zap_report.json
├── src/
│   └── data_protection.py     # Field encryption and masking engine
└── tests/                     # Automated security and policy test suites
    ├── test_crypto.py
    └── test_rbac.py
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

Confirm loopback isolation (listeners must display `127.0.0.1:3000` and `127.0.0.1:8081` with zero bindings to `0.0.0.0`):
```powershell
netstat -ano | findstr "3000 8081"
```

Access the targets in your browser:
* Open `http://127.0.0.1:3000` to interact with OWASP Juice Shop.
* Open `http://127.0.0.1:8081/setup.php` to initialize the DVWA MariaDB database, then log in using default credentials (`admin` / `password`).

### 4. Execute Automated Test Suites
Run the full automated security regression suite (RBAC policy verification and cryptographic tests):
```powershell
py -m pytest -v tests/
```

To run only the cryptographic field-protection unit tests:
```powershell
py -m pytest -v tests/test_crypto.py
```

### 5. Run DAST Baseline Scan
Run the containerized OWASP ZAP baseline scanner against the Juice Shop target:
```powershell
docker run --rm -v "${PWD}/evidence:/zap/wrk/:rw" --network aegis-shield_default ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://aegis-shield-juice-shop-1:3000 -r zap_report.html -J zap_report.json
```

### 6. Tear Down the Lab
```powershell
docker compose -f docker-compose.lab.yml down
```

---

## Verification & Controls

* **Network Boundary Socket Validation:** Ran active socket sweeps via `netstat -ano` confirming ports 3000 and 8081 are strictly bound to `127.0.0.1`, guaranteeing no network interface leakage to external LAN devices.
* **Target Application & DB Initialization:** Verified Juice Shop HTTP response codes and executed DVWA database initialization checks via `/setup.php`, confirming database table creation and query execution.
* **Policy-as-Code & Cryptographic Verification:** Automated unit test assertions validate that unauthorized roles cannot view unmasked payroll data and that Separation of Duties is enforced programmatically.
* **DAST Pipeline Triage:** Triaged automated ZAP scan outputs, documenting true positives in header posture and dismissing false alarms in stateless API endpoints (`docs/zap_scan_triage.md`).
* **Version Control & Releases:** Maintained branch hygiene, verified release tags (`phase-1`, `phase-2`), and archived verifiable execution evidence.

---

## Roadmap

* **Centralized Telemetry & Log Ingestion:** Configure containerized log forwarders for centralized event monitoring and audit logging.
* **Detection Engineering:** Develop custom detection rules mapped to MITRE ATT&CK techniques observed during vulnerability assessments.
* **CI/CD Security Automation:** Integrate static analysis (SAST) and container image vulnerability scanners into pre-commit and deployment pipelines.

---

## Disclaimer

All employee names, compensation records, tax numbers, and accounts used across this repository are entirely fictional and generated strictly for academic, defensive research, and security benchmarking purposes.