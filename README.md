# Aegis Shield — Enterprise Cybersecurity Architecture

Aegis Shield is an enterprise security engineering baseline, defensive governance architecture, and threat detection pipeline developed for Zenith Nova Technologies to safeguard their core Aura Workforce human resources and payroll platform. Designed to protect sensitive employee records and financial compensation transactions from unauthorized disclosure, privilege escalation, and tampering, the project spans secure systems architecture, cryptographic controls, automated security testing, static code review, SIEM correlation, operational incident response, vulnerability remediation, and production go-live sign-off.

- **Live Aegis Security Hub:** https://aegis-shield-90zy.netlify.app/
- **Release Tags:** `phase-1`, `phase-2`, `phase-3`, `phase-4`, `v1.0.0`
- **Go-Live Recommendation:** **Ready with Conditions** (see [`RELEASE_NOTES.md`](./RELEASE_NOTES.md))

---

## Repository Structure

```text
aegis-shield/
├── .github/workflows/
│   └── nightly-security-audit.yml   # Automated nightly CVE & hygiene CI (Final Challenge)
├── README.md                        # Project overview & verification guide
├── RELEASE_NOTES.md                 # v1.0.0 release summary & go-live conditions
├── netlify.toml                     # Public Security Hub Netlify deployment config
├── phase-1/
├── phase-2/
├── phase-3/
└── phase-4/
```

### Phase Directory Index

#### phase-1/ — Foundations & Threat Modelling (AS-01 to AS-04)

- **AS-01:** 4-tier data classification model across 11 relational database tables (`phase-1/docs/`).
- **AS-02:** STRIDE threat register and Level-1 Data Flow Diagram across 3 trust boundaries (`phase-1/docs/threat-model/`).
- **AS-03:** Testable security governance policy pack (POL-01 to POL-10) with verifiable audit metrics (`phase-1/docs/policies/`).
- **AS-04:** Hardened, loopback-isolated multi-container laboratory (`phase-1/docker-compose.lab.yml`).

#### phase-2/ — Access Control & Security Testing (AS-05 to AS-10)

- **AS-05:** 4-role RBAC permission matrix enforcing least privilege and Separation of Duties (`phase-2/docs/rbac_matrix.csv`).
- **AS-06:** Symmetric field-level encryption using Fernet (AES-128-CBC + HMAC-SHA256) and dynamic data masking (`phase-2/src/data_protection.py`).
- **AS-07:** Cryptographic key lifecycle management architecture (`phase-2/docs/key_management_guide.md`).
- **AS-08:** Automated security regression test suites for RBAC and cryptography (`phase-2/tests/`).
- **AS-09:** Authentication posture analysis, credential lockout testing, and OWASP Top 10 assessment (`phase-2/docs/findings_auth.md`).
- **AS-10:** Automated OWASP ZAP dynamic application security testing (DAST) pipeline and false-positive triage (`phase-2/docs/zap_scan_triage.md`).

#### phase-3/ — Finding, Detecting, and Responding (AS-11 to AS-15)

- **AS-11:** Vulnerability reproduction (SQLi, Reflected XSS, IDOR) with developer remediation patches and regression tests (`phase-3/tests/test_validation.py`).
- **AS-12:** Static code analysis (SAST) and secrets auditing using Semgrep, Bandit, and Gitleaks (`phase-3/docs/code_review_report.md`).
- **AS-13:** Tamper-evident audit logging engine utilizing SHA-256 forward cryptographic hash chaining (`phase-3/src/audit_logger.py`).
- **AS-14:** Multi-source SIEM threat correlation engine detecting 13/12 planted attacks and generating an interactive SOC dashboard (`phase-3/src/siem_detector.py`).
- **AS-15:** Production incident response playbooks (Payroll Breach, Ransomware, Insider Threat) and tabletop gap analysis (`phase-3/docs/incident_response_playbooks.md`).

#### phase-4/ — Go-Live: Prove and Release (AS-16 to AS-20)

- **AS-16:** Enterprise Risk Register evaluating 15 threat scenarios (R-01 to R-15) with inherent and post-treatment residual scores mapped to ISO/IEC 27001 and India's DPDP Act 2023 (`phase-4/docs/risk_register.xlsx`).
- **AS-17:** Public Aegis Security Hub built with MkDocs Material and deployed via Netlify (https://aegis-shield-90zy.netlify.app/, `phase-4/security-hub/`).
- **AS-18:** Remediation of Top-5 Critical/High vulnerabilities (SQLi, Salary IDOR, Secret/Cookie hardening, Dual-Control SoD Bulk Export, Profile XSS), Nginx reverse-proxy hardening (`nginx_hardened.conf`), and automated retest verification (`phase-4/remediation/verify_remediation.py`).
- **AS-19:** 12-finding CVSS v3.1 Penetration Test & Retest Report (`phase-4/docs/penetration_test_report.pdf`) and one-page non-technical Executive Brief (`phase-4/docs/executive_brief.pdf`).
- **AS-20:** Two-page Staff Awareness Guide (`phase-4/docs/staff_awareness_guide.pdf`), Ready with Conditions go-live recommendation, automated nightly security-hygiene CI + RFC 9116 `/.well-known/security.txt` (built on branch `feat/nightly-security-audit`), and v1.0.0 release sign-off.

## Prerequisites & Environment Setup

Ensure the following tools are installed on your host machine:

- **Python:** 3.10+ with the required libraries:

  ```bash
  pip install pytest cryptography flask mkdocs-material fpdf2 openpyxl
  ```

- **Docker & Docker Compose:** Required for running the local vulnerability laboratory.
- **Operating System:** Compatible with Windows (PowerShell), Linux, or macOS.

## How to Run & Verify

### Phase 1: Deploying & Validating the Laboratory

Phase 1 provides the containerized local laboratory containing OWASP Juice Shop and DVWA, isolated strictly to loopback interfaces.

1. Navigate to the Phase 1 directory:

   ```powershell
   cd phase-1
   ```

2. Launch the isolated laboratory containers:

   ```powershell
   docker compose -f docker-compose.lab.yml up -d
   ```

3. Verify loopback isolation (zero bindings to `0.0.0.0`):

   ```powershell
   netstat -ano | findstr "3000 8081"
   ```

   **Expected output:** Ports 3000 and 8081 must bind strictly to `127.0.0.1`.

4. Access the application targets in your browser:

   - **OWASP Juice Shop:** http://127.0.0.1:3000
   - **DVWA:** http://127.0.0.1:8081/setup.php (Click **Create / Reset Database**, then log in with `admin` / `password`.)

5. Tear down the lab when finished and return to the repository root:

   ```powershell
   docker compose -f docker-compose.lab.yml down
   cd ..
   ```

### Phase 2: Running Cryptography, RBAC Tests & DAST Scans

Phase 2 enforces Role-Based Access Control (RBAC), field-level encryption, dynamic masking, and automated dynamic scanning.

1. Navigate to the Phase 2 directory:

   ```powershell
   cd phase-2
   ```

2. Execute the Phase 2 automated security test suite:

   ```powershell
   py -m pytest -v tests/
   ```

   **What this validates:**
   - `tests/test_crypto.py`: Verifies Fernet symmetric encryption, decryption failure on tampered ciphertexts, wrong-key rejections, and dynamic role-conditioned salary/bank masking.
   - `tests/test_rbac.py`: Verifies 4-role least privilege, Separation of Duties (preventing HR payroll creators from approving runs), profile-view permissions, and immutable audit access.

3. Run the containerized OWASP ZAP DAST scan (optional / reference):

   ```powershell
   docker run --rm -v "${PWD}/evidence:/zap/wrk/:rw" --network host ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://127.0.0.1:3000 -r zap_report.html -J zap_report.json
   ```

   Scan outputs and triage rationale are archived in `evidence/zap_report.html` and `docs/zap_scan_triage.md`.

4. Return to the repository root:

   ```powershell
   cd ..
   ```

### Phase 3: Executing Tests, Tamper Detection & SIEM Engine

Phase 3 implements exploit regression testing, cryptographic hash-chain audit logging, and automated multi-source SIEM threat correlation.

1. Navigate to the Phase 3 directory:

   ```powershell
   cd phase-3
   ```

2. Run the full Phase 3 automated regression suite (24 tests):

   ```powershell
   py -m pytest -v tests/
   ```

   **Verification results (24/24 passed in ~1.02s):**
   - `test_audit_logger.py` (3 tests): Event recording, sensitive data sanitization, and automated tamper detection.
   - `test_crypto.py` (5 tests): Cryptographic integrity, key validation, and data masking.
   - `test_rbac.py` (10 tests): Least-privilege authorization and Separation of Duties enforcement.
   - `test_siem_detector.py` (3 tests): Threshold detection, critical severity classifications, and impossible travel geo-velocity windows.
   - `test_validation.py` (3 tests): Regression assertions proving fixes against SQLi, XSS, and IDOR attacks.

3. Run the Cryptographic Audit Tamper Detection Demo (AS-13):

   ```powershell
   py tests/demo_audit_tampering.py
   ```

   **Demonstrates:**
   - Sequential SHA-256 forward hash-chain calculation.
   - Simulates rogue database row modification and proves the verification routine halts immediately upon detecting hash mismatch.

4. Execute the SIEM Multi-Source Threat Correlation Pipeline (AS-14):

   ```powershell
   # Run correlation engine across auth_events.csv, payroll_audit_events.csv, and web_access.log
   py src/siem_detector.py
   ```

   Identifies 13 attack scenarios across brute force, password spraying, impossible travel, insider snooping, and web injection.

5. Generate and inspect the interactive SOC Detection Dashboard:

   ```powershell
   py src/generate_dashboard.py
   ```

   Open `evidence/siem_dashboard.html` in your browser to view severity-ranked security incidents, compromised identities, and decoded attack telemetry.

6. Review Incident Response Playbooks & Tabletop Analysis (AS-15):

   Inspect `docs/incident_response_playbooks.md` for production-grade first-30-minute containment protocols, statutory reporting windows (CERT-In 6-hour / DPDP 72-hour), and emergency containment delegation matrices.

7. Return to the repository root:

   ```powershell
   cd ..
   ```

### Phase 4: Remediation Retesting, Security Hygiene & Go-Live Verification

Phase 4 validates the Top-5 vulnerability fixes, runs the automated security hygiene checks from the Final Challenge, and builds the public Security Hub. The following commands run from the **repository root**.

1. Run the Sprint 18 Vulnerability Remediation Retest Suite (AS-18):

   ```powershell
   py phase-4/remediation/verify_remediation.py
   ```

   **Validates (5/5 passed):**
   - **F-01 (SQLi Auth Bypass):** `' OR '1'='1` login payload blocked (HTTP 401).
   - **F-02 (Salary IDOR):** Cross-employee `/salary/<emp_id>` access blocked (HTTP 403).
   - **F-03 (Secret & Session Posture):** Environment-enforced `FLASK_SECRET_KEY` and `HttpOnly`/`Secure`/`SameSite=Strict` flags verified.
   - **F-04 (Bulk Payroll Export):** Unapproved export blocked (HTTP 403); dual-control `SOD-APPROVED-*` token export allowed (HTTP 200).
   - **F-05 (Profile XSS & Headers):** `<script>` payloads escaped (`&lt;script&gt;`) with CSP and `X-Frame-Options: DENY` headers active.

2. Run the Final Challenge Automated Security Hygiene Check (AS-20):

   ```powershell
   py phase-4/remediation/audit_dependencies.py
   ```

   **Validates (3/3 passed):** Pinned production dependencies, `debug=False` and `FLASK_SECRET_KEY` enforcement, and RFC 9116 `/.well-known/security.txt` fields.

3. Verify Strict MkDocs Security Hub Build (AS-17):

   ```powershell
   py -m mkdocs build --strict -f phase-4/security-hub/mkdocs.yml -d ../../site
   Remove-Item -Recurse -Force site
   ```

4. Review Executive, Technical & Staff Deliverables (`phase-4/docs/`):

   - `risk_register.xlsx`: 15 enterprise risks with inherent vs. post-treatment residual scores.
   - `penetration_test_report.pdf`: 12 CVSS v3.1-scored findings with positive controls and retest results.
   - `executive_brief.pdf`: One-page plain-language summary for executive leadership.
   - `staff_awareness_guide.pdf`: Two-page employee guide covering phishing, passphrases, MFA, and incident reporting.

## Verification & Metrics Summary

| Milestone | Key Metric / Verification Goal | Result | Status |
|---|---|---|---|
| Phase 1 | Loopback interface isolation (`127.0.0.1`) | Zero `0.0.0.0` listening sockets | VERIFIED |
| Phase 2 | RBAC Separation of Duties & Cryptographic Masking | 15 unit tests passed | VERIFIED |
| Phase 3 | Regression Test Suite (`pytest`) | 24 / 24 tests passed (1.02s) | VERIFIED |
| Phase 3 | SIEM Correlation Engine Attack Capture Rate | 13 detected / 12 required (108%) | VERIFIED |
| Phase 3 | SHA-256 Audit Log Tamper Detection | Mathematical chain failure caught | VERIFIED |
| Phase 3 | SAST Code Review & Secrets Auditing | Clean scans (Bandit, Semgrep, Gitleaks) | VERIFIED |
| Phase 4 | Top-5 Vulnerability Remediation Retest (`verify_remediation.py`) | 5 / 5 exploit checks blocked | VERIFIED |
| Phase 4 | Enterprise Risk Register & CVSS Pentest Reporting | 15 risks treated; 12 CVSS findings scored | VERIFIED |
| Phase 4 | Final Challenge Nightly CI & RFC 9116 Hygiene Audit | 3 / 3 checks passed (`feat/nightly-security-audit`) | VERIFIED |
| Phase 4 | Public Security Hub & Release Sign-Off | Live on Netlify; tagged `phase-4` & `v1.0.0` | VERIFIED |

## Go-Live Sign-Off Conditions (v1.0.0)

Aura Workforce is formally assessed as **Ready with Conditions** for production launch:

- Enforce TOTP/WebAuthn Multi-Factor Authentication (F-06 / R-06) for all HR and Admin accounts prior to onboarding live employee data.
- Inject `FLASK_SECRET_KEY` and `FERNET_MASTER_KEY` via production secret stores with TLS 1.2/1.3 certificates active in `nginx_hardened.conf`.
- Complete mandatory HR and payroll staff onboarding using `phase-4/docs/staff_awareness_guide.pdf`.

## Disclaimer

All employee names, compensation figures, bank accounts, and corporate logs contained in this repository are entirely synthetic and generated strictly for defensive cybersecurity engineering, academic research, and compliance evaluation.