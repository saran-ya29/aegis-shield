# Aegis Shield — Enterprise Cybersecurity Architecture

Aegis Shield is an enterprise security engineering baseline and defensive governance architecture developed for Zenith Nova Technologies to safeguard the Aura Workforce human resources and payroll platform.

---

## Consolidated Repository Structure

This repository is organized into distinct milestone phases:

* **[phase-1/](./phase-1/) — Foundations & Threat Modelling (AS-01 to AS-04)**
  * 4-tier data classification across 11 relational schema tables.
  * STRIDE threat register and Level-1 Data Flow Diagram across 3 trust boundaries.
  * Testable security governance policy pack (`POL-01` to `POL-10`).
  * Hardened, loopback-isolated Docker Compose laboratory (`OWASP Juice Shop` & `DVWA`).

* **[phase-2/](./phase-2/) — Access Control & Security Testing (AS-05 to AS-10)**
  * 4-role RBAC permission matrix enforcing least privilege and Separation of Duties.
  * Symmetric field-level encryption (Fernet) and role-conditioned data masking.
  * Authentication posture testing and credential lockout analysis.
  * Automated OWASP ZAP dynamic application security testing (DAST) pipeline.

* **[phase-3/](./phase-3/) — Finding, Detecting, and Responding (AS-11 to AS-15)**
  * Lab vulnerability reproduction (SQLi, XSS, IDOR) with developer remediation patches.
  * Static code analysis (SAST) and secrets auditing using Semgrep, Bandit, and Gitleaks.
  * Tamper-evident audit logging engine utilizing SHA-256 forward cryptographic hash chaining.
  * Multi-source SIEM threat correlation engine detecting 13/12 planted attacks.
  * Interactive SOC detection dashboard and incident response playbooks (aligned with CERT-In/DPDP).

* **phase-4/ — Go-Live: Harden, Publish & Sign Off (AS-16 to AS-20)**
  * *To be added after completion.*