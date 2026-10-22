# Aura Workforce: Information Security Policy Pack

## Document Control & Governance
* **Classification:** Internal Governance Document
* **Effective Date:** 2026-10-01
* **Review Cycle:** Annual (Next Review: 2027-10-01)
* **Policy Owner:** Information Security & Compliance Team

---

## Think for Yourself: Password Rule Testability
* **Vague / Untestable Rule:** *"Be careful with passwords."*
* **Rewritten Testable Rules:**
  1. `RULE-AUTH-01`: All user passwords must contain a minimum of 14 characters, including at least three of the following: uppercase letters, lowercase letters, numerals, and special characters.
  2. `RULE-AUTH-02`: Multi-Factor Authentication (MFA) using FIDO2 or TOTP must be enforced for all administrative and finance accounts before granting access to internal endpoints.
  3. `RULE-AUTH-03`: Passwords must be checked against known breached credential databases (e.g., HaveIBeenPwned k-anonymity API) during registration and reset, rejecting any matches.

---

## Peer Review Note
* **Reviewer:** Karthik R. (Product Operations Lead — Non-Security Peer)
* **Policies Reviewed:** POL-01 (Access Control) and POL-06 (Incident Response)
* **Feedback Received:**
  1. *POL-01:* The offboarding rule did not specify what happens to an employee's scheduled calendar invites and automated email forwards when an account is disabled.
  2. *POL-06:* The incident reporting escalation timeline ("immediately") was ambiguous for staff working across different shifts.
* **Changes Made Based on Feedback:**
  1. Updated `POL-01 Rule 4` to state explicitly that deprovisioning automatically revokes active tokens and terminates mailbox routing without waiting for manager reassignment.
  2. Updated `POL-06 Rule 2` with an objective operational metric: security incidents must be reported via the internal incident portal within 60 minutes of detection.

---

## POL-01: Access Control Policy
* **Purpose:** Ensure least privilege, role segregation, and controlled account lifecycles.
* **Scope:** All Aura Workforce systems, databases, APIs, and cloud infrastructure.
* **Threat Mapping:** TM-02 (Admin Takeover), TM-03 (Peer Salary IDOR), TM-09 (Privilege Escalation), TM-22 (Expense Self-Approval).
* **Numbered Testable Rules:**
  1. All access to production data must follow Role-Based Access Control (RBAC); default access for any new account is zero privileges.
  2. Administrative privileges are restricted to verified IT and Security personnel; no user may approve their own expense or compensation changes.
  3. User access rights must be audited quarterly; dormant accounts inactive for more than 90 days must be disabled automatically.
  4. Deprovisioning of departing personnel must complete within 24 hours of their exit date, revoking all active sessions and API keys immediately.
* **Roles & Enforcement:** Identity Admins enforce provisioning; HR Ops submits exit tickets.
* **Exceptions:** Temporary elevated access requires written CISO sign-off and expires within 72 hours.

---

## POL-02: Passwords and Multi-Factor Authentication (MFA) Policy
* **Purpose:** Protect identity verification and prevent unauthorized perimeter access.
* **Scope:** All employees, contractors, and external vendors accessing Aura Workforce.
* **Threat Mapping:** TM-02 (Credential Stuffing), TM-11 (Session Hijacking), TM-15 (Password Spray).
* **Numbered Testable Rules:**
  1. All passwords must have a minimum length of 14 characters and must not match the user's username or email prefix.
  2. Multi-Factor Authentication (MFA) via TOTP or FIDO2 hardware keys is mandatory for all user accounts; SMS-based OTP is prohibited.
  3. Accounts must lock out for 30 minutes after 5 consecutive failed authentication attempts from a single IP or user account.
  4. Shared or generic accounts (e.g., `admin@`, `support@`) are prohibited; all credentials must tie to an individual identity.
* **Roles & Enforcement:** Enforced automatically by the identity provider (IdP).
* **Exceptions:** Service accounts using mTLS or API keys are exempt from MFA but must rotate keys every 90 days.

---

## POL-03: Data Classification and Handling Policy
* **Purpose:** Define handling, labeling, and operational controls across data tiers.
* **Scope:** All 11 platform tables, data backups, exports, and shared documents.
* **Threat Mapping:** TM-03 (Salary IDOR), TM-08 (Medical Leave Exfiltration), TM-14 (Tax TDS Leak), TM-20 (Client Risk Scoring Leak).
* **Numbered Testable Rules:**
  1. All enterprise data columns must be classified into one of four tiers: Public, Internal, Confidential, or Restricted.
  2. Restricted assets (e.g., `payroll_items.net_pay`, `employees.date_of_birth`) must be masked in UI views and encrypted at rest using AES-256.
  3. Bulk downloads of Confidential or Restricted data exceeding 100 records require an explicit business justification logged in the audit stream.
  4. Production data must never be copied to non-production environments without automated tokenization or pseudonymization.
* **Roles & Enforcement:** Data Engineering and SecOps enforce schema tags; Data Protection Officer (DPO) audits compliance.
* **Exceptions:** Anonymized statistical datasets used for compliance reporting are exempt.

---

## POL-04: Cryptography and Key Management Policy
* **Purpose:** Maintain data confidentiality and integrity in transit and at rest.
* **Scope:** All databases, message queues, public endpoints, and internal microservices.
* **Threat Mapping:** TM-01 (Batch Input Tampering), TM-10 (Invoice MITM), TM-17 (Rogue DB Client), TM-23 (DNS/Traffic Spoofing).
* **Numbered Testable Rules:**
  1. All external web and API communications must enforce TLS 1.3; TLS 1.0 and 1.1 are permanently disabled.
  2. Database storage volumes and sensitive fields must use AES-256 encryption at rest managed through a centralized KMS.
  3. Cryptographic master keys must rotate every 365 days; key access logs must be audited monthly.
  4. All inter-service communication across trust boundaries must use Mutual TLS (mTLS) with internal PKI certificates.
* **Roles & Enforcement:** DevOps and Platform Security manage certificate rotation and KMS access.
* **Exceptions:** Legacy sandbox environments running isolated mock containers are exempt from HSM-backed KMS.

---

## POL-05: Logging and Monitoring Policy
* **Purpose:** Provide forensic visibility, anomaly detection, and tamper-resistant audit trails.
* **Scope:** All application services, network gateways, container hosts, and databases.
* **Threat Mapping:** TM-06 (Unlogged Pay Approvals), TM-13 (Leave Repudiation), TM-19 (Audit File Tampering).
* **Numbered Testable Rules:**
  1. All authentication events, privilege elevations, and financial record updates must log timestamp, user ID, source IP, and action.
  2. Application logs must never contain cleartext passwords, payment card numbers, or government tax identifiers.
  3. Security and audit logs must stream to an external, write-once SIEM vault with 365-day retention.
  4. Alerts must trigger within 5 minutes when more than 10 authorization failures occur from a single user within 60 seconds.
* **Roles & Enforcement:** SecOps maintains log ingestion pipelines; Internal Audit reviews compliance quarterly.
* **Exceptions:** Local debugging logs may retain verbose traces in non-production environments for up to 7 days.

---

## POL-06: Incident Response Policy
* **Purpose:** Detect, contain, eradicate, and recover from cybersecurity incidents rapidly.
* **Scope:** All Aura Workforce assets, cloud infrastructure, and personnel.
* **Threat Mapping:** TM-01 (Payroll Tampering), TM-02 (Admin Account Takeover), TM-25 (Ransomware on Backups).
* **Numbered Testable Rules:**
  1. Incident response operations must follow the SANS 6-phase framework: Preparation, Identification, Containment, Eradication, Recovery, and Lessons Learned.
  2. Any suspected security breach or credential compromise must be reported via the security portal within 60 minutes of discovery.
  3. Critical severity incidents (e.g., unauthorized access to Restricted payroll data) require containment action within 2 hours of verification.
  4. Post-incident root cause analysis (RCA) and remediation action items must be published within 5 business days of incident closure.
* **Roles & Enforcement:** Incident Response Team (IRT) leads handling; CISO holds containment sign-off authority.
* **Exceptions:** Routine automated spam/phishing quarantine actions do not trigger full IRT escalation.

---

## POL-07: Backup and Disaster Recovery Policy
* **Purpose:** Ensure business continuity and resilience against data corruption or ransomware.
* **Scope:** Central database, general ledger state, container configurations, and configuration code.
* **Threat Mapping:** TM-07 (DB Connection Starvation), TM-21 (Batch Processing Exhaustion), TM-25 (Ransomware).
* **Numbered Testable Rules:**
  1. The 3-2-1 backup rule is mandatory: 3 copies of data, 2 different media types, 1 copy stored in an offsite, immutable air-gapped vault.
  2. Automated daily database snapshots must have a Recovery Point Objective (RPO) of ≤ 1 hour and Recovery Time Objective (RTO) of ≤ 4 hours.
  3. Backup archives must be encrypted with AES-256 before transmission and stored with Write-Once-Read-Many (WORM) retention locks.
  4. Disaster recovery and full database restoration drills must be executed and documented semi-annually.
* **Roles & Enforcement:** Database Administrators manage backup jobs; SecOps verifies restoration integrity.
* **Exceptions:** Ephemeral test database instances do not require persistent backups.

---

## POL-08: Secure Development Lifecycle (SDLC) Policy
* **Purpose:** Eliminate architectural weaknesses and vulnerabilities prior to production deployment.
* **Scope:** All Aura Workforce source code repositories, CI/CD pipelines, and application artifacts.
* **Threat Mapping:** TM-05 (AI Data Poisoning), TM-09 (JWT Role Forgery), TM-12 (SQL Injection), TM-24 (Stack Trace Leak).
* **Numbered Testable Rules:**
  1. Direct code commits to the `main` branch are blocked; all code changes require a pull request approved by at least one peer reviewer.
  2. Automated CI/CD pipelines must execute Static Application Security Testing (SAST) and secret scanning on every pull request.
  3. Deployments are blocked if any dependency contains unmitigated Critical or High severity CVE vulnerabilities.
  4. Parameterized queries or ORM abstractions are mandatory across all database queries; dynamic string concatenation in SQL is prohibited.
* **Roles & Enforcement:** Application Security engineers maintain pipeline scanners; lead developers enforce code reviews.
* **Exceptions:** Emergency hotfixes require dual-approval from the Engineering Lead and Security Lead before bypass.

---

## POL-09: Vendor and Third-Party Management Policy
* **Purpose:** Minimize supply chain vulnerabilities, third-party data exposure, and external service risks.
* **Scope:** All third-party software, cloud service providers, and outsourced contractors.
* **Threat Mapping:** TM-10 (Invoice Tampering), TM-16 (Vendor Privilege Escalation), TM-23 (DNS Spoofing).
* **Numbered Testable Rules:**
  1. All third-party vendors processing Aura Workforce data must hold active SOC 2 Type II or ISO 27001 certifications.
  2. Data Processing Agreements (DPAs) with mandatory data breach notification windows (≤ 24 hours) must be executed before granting data access.
  3. External vendor network access must route through a dedicated bastion host with session recording and mandatory MFA.
  4. Vendor access credentials and API keys must be revoked within 24 hours of contract termination or project completion.
* **Roles & Enforcement:** Legal & Compliance reviews DPAs; Procurement and SecOps conduct annual vendor audits.
* **Exceptions:** Low-risk SaaS tools processing only Public marketing data require simplified risk assessments.

---

## POL-10: Acceptable Use and Security Awareness Policy
* **Purpose:** Govern authorized workplace system usage and reinforce employee security vigilance.
* **Scope:** All full-time employees, contractors, and third parties utilizing corporate assets.
* **Threat Mapping:** TM-02 (Credential Phishing), TM-11 (Session Theft), TM-18 (Expense Tampering).
* **Numbered Testable Rules:**
  1. Corporate devices and accounts are for authorized business operations only; personal data scraping or shadow IT software is prohibited.
  2. Employees must complete mandatory security awareness training upon onboarding and annually thereafter.
  3. Sensitive workplace discussions and screen viewing of Restricted data are prohibited in unshielded public spaces.
  4. All workstations must lock automatically after a maximum of 5 minutes of user inactivity.
* **Roles & Enforcement:** People Operations tracks training completion; IT Operations manages endpoint screen-lock policies.
* **Exceptions:** None; applies universally to all personnel.