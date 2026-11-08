# Aegis Shield — Enterprise Cybersecurity Architecture

Aegis Shield is an enterprise security engineering baseline, defensive governance architecture, and threat detection pipeline developed for Zenith Nova Technologies to safeguard their core Aura Workforce human resources and payroll platform. Designed to protect sensitive employee records and financial compensation transactions from unauthorized disclosure, privilege escalation, and tampering, the project spans secure systems architecture, cryptographic controls, automated security testing, static code review, SIEM correlation, and operational incident response.

---

## Repository Structure

```text
aegis-shield/
├── README.md        # project overview
├── phase-1/
├── phase-2/
├── phase-3/
└── phase-4/         # add after completion
```

### Phase Directory Index

* [**phase-1/**](./phase-1/) **— Foundations & Threat Modelling (AS-01 to AS-04)**
  * **AS-01:** 4-tier data classification model across 11 relational database tables (`phase-1/docs/`).
  * **AS-02:** STRIDE threat register and Level-1 Data Flow Diagram across 3 trust boundaries (`phase-1/docs/threat-model/`).
  * **AS-03:** Testable security governance policy pack (`POL-01` to `POL-10`) with verifiable audit metrics (`phase-1/docs/policies/`).
  * **AS-04:** Hardened, loopback-isolated multi-container laboratory (`phase-1/docker-compose.lab.yml`).

* [**phase-2/**](./phase-2/) **— Access Control & Security Testing (AS-05 to AS-10)**
  * **AS-05:** 4-role RBAC permission matrix enforcing least privilege and Separation of Duties (`phase-2/docs/rbac_matrix.csv`).
  * **AS-06:** Symmetric field-level encryption using Fernet (AES-128-CBC + HMAC-SHA256) and dynamic data masking (`phase-2/src/data_protection.py`).
  * **AS-07:** Cryptographic key lifecycle management architecture (`phase-2/docs/key_management_guide.md`).
  * **AS-08:** Automated security regression test suites for RBAC and cryptography (`phase-2/tests/`).
  * **AS-09:** Authentication posture analysis, credential lockout testing, and OWASP Top 10 assessment (`phase-2/docs/findings_auth.md`).
  * **AS-10:** Automated OWASP ZAP dynamic application security testing (DAST) pipeline and false-positive triage (`phase-2/docs/zap_scan_triage.md`).

* [**phase-3/**](./phase-3/) **— Finding, Detecting, and Responding (AS-11 to AS-15)**
  * **AS-11:** Vulnerability reproduction (SQLi, Reflected XSS, IDOR) with developer remediation patches and regression tests (`phase-3/tests/test_validation.py`).
  * **AS-12:** Static code analysis (SAST) and secrets auditing using Semgrep, Bandit, and Gitleaks (`phase-3/docs/code_review_report.md`).
  * **AS-13:** Tamper-evident audit logging engine utilizing SHA-256 forward cryptographic hash chaining (`phase-3/src/audit_logger.py`).
  * **AS-14:** Multi-source SIEM threat correlation engine detecting 13/12 planted attacks and generating an interactive SOC dashboard (`phase-3/src/siem_detector.py`).
  * **AS-15:** Production incident response playbooks (Payroll Breach, Ransomware, Insider Threat) and tabletop gap analysis (`phase-3/docs/incident_response_playbooks.md`).

* **phase-4/ — Go-Live: Harden, Publish & Sign Off (AS-16 to AS-20)**
  * *To be added after completion.*

---

## Prerequisites & Environment Setup

Ensure the following tools are installed on your host machine:

* **Python:** 3.10+ installed with required libraries:
  ```powershell
  pip install pytest cryptography
  ```
* **Docker & Docker Compose:** Required for running the local vulnerability laboratory.
* **Operating System:** Compatible with Windows (PowerShell), Linux, or macOS.

---

## How to Run & Verify

### Phase 1: Deploying & Validating the Laboratory

Phase 1 provides the containerized local laboratory containing OWASP Juice Shop and DVWA, isolated strictly to loopback interfaces.

1. **Navigate to the Phase 1 directory:**
   ```powershell
   cd phase-1
   ```

2. **Launch the isolated laboratory containers:**
   ```powershell
   docker compose -f docker-compose.lab.yml up -d
   ```

3. **Verify loopback isolation (Zero bindings to `0.0.0.0`):**
   ```powershell
   netstat -ano | findstr "3000 8081"
   ```
   *Expected output:* Port `3000` and `8081` must bind strictly to `127.0.0.1`.

4. **Access the application targets in your browser:**
   * **OWASP Juice Shop:** `http://127.0.0.1:3000`
   * **DVWA:** `http://127.0.0.1:8081/setup.php` (Click *Create / Reset Database*, then log in with `admin` / `password`).

5. **Tear down the lab when finished:**
   ```powershell
   docker compose -f docker-compose.lab.yml down
   cd ..
   ```

---

### Phase 2: Running Cryptography, RBAC Tests & DAST Scans

Phase 2 enforces Role-Based Access Control (RBAC), field-level encryption, dynamic masking, and automated dynamic scanning.

1. **Navigate to the Phase 2 directory:**
   ```powershell
   cd phase-2
   ```

2. **Execute the Phase 2 automated security test suite:**
   ```powershell
   py -m pytest -v tests/
   ```
   *What this validates:*
   * `tests/test_crypto.py`: Verifies Fernet symmetric encryption, decryption failure on tampered ciphertexts, wrong-key rejections, and dynamic role-conditioned salary/bank masking.
   * `tests/test_rbac.py`: Verifies 4-role least privilege, Separation of Duties (preventing HR payroll creators from approving runs), profile-view permissions, and immutable audit access.

3. **Run the containerized OWASP ZAP DAST scan (Optional / Reference):**
   ```powershell
   docker run --rm -v "${PWD}/evidence:/zap/wrk/:rw" --network host ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://127.0.0.1:3000 -r zap_report.html -J zap_report.json
   ```
   Scan outputs and triage rationale are archived in `evidence/zap_report.html` and `docs/zap_scan_triage.md`.

4. **Return to repository root:**
   ```powershell
   cd ..
   ```

---

### Phase 3: Executing Tests, Tamper Detection & SIEM Engine

Phase 3 implements exploit regression testing, cryptographic hash-chain audit logging, and automated multi-source SIEM threat correlation.

1. **Navigate to the Phase 3 directory:**
   ```powershell
   cd phase-3
   ```

2. **Run the full Phase 3 automated regression suite (24 tests):**
   ```powershell
   py -m pytest -v tests/
   ```
   *Verification results (24/24 passed in ~1.02s):*
   * `test_audit_logger.py` (3 tests): Event recording, sensitive data sanitization, and automated tamper detection.
   * `test_crypto.py` (5 tests): Cryptographic integrity, key validation, and data masking.
   * `test_rbac.py` (10 tests): Least-privilege authorization and Separation of Duties enforcement.
   * `test_siem_detector.py` (3 tests): Threshold detection, critical severity classifications, and impossible travel geo-velocity windows.
   * `test_validation.py` (3 tests): Regression assertions proving fixes against SQLi, XSS, and IDOR attacks.

3. **Run the Cryptographic Audit Tamper Detection Demo (AS-13):**
   ```powershell
   py tests/demo_audit_tampering.py
   ```
   *Demonstrates:*
   * Sequential SHA-256 forward hash-chain calculation:
     $$\text{Hash}_n = \text{SHA256}(\text{Data}_n \parallel \text{Hash}_{n-1})$$
   * Simulates rogue database row modification and proves the verification routine halts immediately upon detecting hash mismatch.

4. **Execute the SIEM Multi-Source Threat Correlation Pipeline (AS-14):**
   ```powershell
   # Run correlation engine across auth_events.csv, payroll_audit_events.csv, and web_access.log
   py src/siem_detector.py
   ```
   *Identifies 13 attack scenarios across brute force, password spraying, impossible travel, insider snooping, and web injection.*

5. **Generate and inspect the interactive SOC Detection Dashboard:**
   ```powershell
   py src/generate_dashboard.py
   ```
   Open `evidence/siem_dashboard.html` in your browser to view severity-ranked security incidents, compromised identities, and decoded attack telemetry.

6. **Review Incident Response Playbooks & Tabletop Analysis (AS-15):**
   Inspect `docs/incident_response_playbooks.md` for production-grade first-30-minute containment protocols, statutory reporting windows (CERT-In 6-hour / DPDP 72-hour), and emergency containment delegation matrices.

7. **Return to repository root:**
   ```powershell
   cd ..
   ```

---

## Verification & Metrics Summary

| Milestone | Key Metric / Verification Goal | Result | Status |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Loopback interface isolation (`127.0.0.1`) | Zero `0.0.0.0` listening sockets | **VERIFIED** |
| **Phase 2** | RBAC Separation of Duties & Cryptographic Masking | 15 unit tests passed | **VERIFIED** |
| **Phase 3** | Regression Test Suite (`pytest`) | 24 / 24 tests passed (1.02s) | **VERIFIED** |
| **Phase 3** | SIEM Correlation Engine Attack Capture Rate | 13 detected / 12 required (108%) | **VERIFIED** |
| **Phase 3** | SHA-256 Audit Log Tamper Detection | Mathematical chain failure caught | **VERIFIED** |
| **Phase 3** | SAST Code Review & Secrets Auditing | Clean scans (Bandit, Semgrep, Gitleaks) | **VERIFIED** |

---

## Disclaimer

All employee names, compensation figures, bank accounts, and corporate logs contained in this repository are entirely synthetic and generated strictly for defensive cybersecurity engineering, academic research, and compliance evaluation.