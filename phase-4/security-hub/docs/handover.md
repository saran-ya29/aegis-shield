# Staff Awareness Guide, Go-Live Sign-Off & Deliverable Index (Task 20)

!!! success "Final Go-Live Recommendation: READY WITH CONDITIONS (Release v1.0.0)"
    All Critical vulnerabilities (`F-01`?`F-03`) and High application/data risks (`F-04`, `F-05`, `F-07`, `F-08`) are mitigated and verified. Production launch is approved subject to mandatory HR/Admin MFA enforcement (`F-06`), production secret injection, and staff awareness onboarding.

---

# Final Go-Live Security Recommendation & Consolidated Handover Report

**System Assessed:** Aura Workforce HR & Payroll Platform (Zenith Nova Technologies Simulation)  
**Assessment Lead:** Saranya S | **Date:** November 20, 2026 | **Release Tag:** `v1.0.0`  

---

## 1. Executive Go-Live Decision: READY WITH CONDITIONS

Based on end-to-end architecture review, STRIDE threat modeling, static/dynamic penetration testing, Sprint 18 code remediation, and automated SIEM verification across Phases 1?4, the **Aura Workforce** platform is formally assessed as:

> **FINAL RECOMMENDATION: READY WITH CONDITIONS (Conditional Go-Live Approval)**

### Evidence Supporting Conditional Approval
1. **All Critical Application Flaws Eliminated (`F-01`, `F-02`, `F-03`):** Parameterized SQL queries, strict object-level ownership checks on `/salary/<emp_id>`, and environment-enforced `FLASK_SECRET_KEY` with `HttpOnly`/`Secure`/`SameSite=Strict` cookies passed automated retest verification (`phase-4/remediation/verify_remediation.py`).
2. **Insider Bulk-Export & XSS Controls Verified (`F-04`, `F-05`, `F-09`):** Bulk payroll exports require dual-control Separation of Duties tokens (`SOD-APPROVED-*`), Nginx enforces rate limiting (`10r/s` API, `5r/m` login) and security headers (`CSP`, `HSTS`, `X-Frame-Options: DENY`), and profile rendering escapes HTML output.
3. **Cryptographic Storage & Forensic Integrity Active (`F-07`, `F-08`):** Sensitive salary/bank fields are encrypted at rest via `Fernet` (`phase-2/src/data_protection.py`), and audit logs are protected by a tamper-evident SHA-256 hash chain (`phase-3/src/audit_logger.py`).
4. **Automated CI & Hygiene Guardrails Merged (`F-10`, `F-12`):** Nightly dependency/hygiene auditing (`.github/workflows/nightly-security-audit.yml`) and RFC 9116 `/.well-known/security.txt` were built on branch `feat/nightly-security-audit` and merged into `main`.

### Mandatory Conditions Before Opening Production Traffic
1. **Condition 1 ? Enforce TOTP/WebAuthn MFA for HR & Admin Roles (`F-06` / `R-06`):** Single-factor password authentication must be upgraded to mandatory MFA for all `HR` and `Admin` accounts prior to onboarding live employee data.
2. **Condition 2 ? Production Secret Injection & TLS Termination:** `FLASK_SECRET_KEY` and `FERNET_MASTER_KEY` must be injected via production secrets management (never committed to Git), fronted by TLS 1.2/1.3 certificates in `nginx_hardened.conf`.
3. **Condition 3 ? Complete Staff Security Briefing:** All HR and payroll operators must complete the 2-page *Aura Workforce Staff Security Awareness Guide* prior to receiving production credentials.

---

## 2. Honest Residual Risk & CEO Explanation
* **Biggest Remaining Unfixed Risk (`F-06` ? Password-Only Login Without MFA):** While SQL injection, IDOR, XSS, and bulk-export abuse are fixed in code, an attacker who steals an HR user's password via phishing or credential stuffing could still authenticate until MFA is turned on at the identity provider layer.
* **Plain-Language CEO Explanation:** *"We fixed every software flaw that let someone bypass login or peek at another person's paycheck, and we locked bulk payroll downloads behind two-person approval. The one door still relying on a single lock is password-only login for HR staff?turning on two-step verification (MFA) before launch closes that final gap."*

---

## 3. Final Challenge Summary (`feat/nightly-security-audit`)
* **Decision:** Built an automated **Nightly Dependency & Security Hygiene Audit** pipeline on dedicated branch `feat/nightly-security-audit` and merged into `main`.
* **What Was Built:**
  1. `phase-4/remediation/audit_dependencies.py`: Automated check verifying pinned package versions, absence of `debug=True`, environment-enforced `FLASK_SECRET_KEY`, and valid RFC 9116 `security.txt`.
  2. `.github/workflows/nightly-security-audit.yml`: Scheduled nightly `02:00 UTC` GitHub Actions job running both the custom hygiene check and `pip-audit`.
  3. `phase-4/remediation/payroll_portal/.well-known/security.txt`: Standardized security disclosure contact file closing Finding `F-12`.
* **Why:** Prevents silent security regressions and unpatched third-party library vulnerabilities after handover.

---

## 4. Complete Programme Deliverable Index (Phases 1?4)

| Phase | Deliverable | Repository Path / Hub Section |
| :--- | :--- | :--- |
| **Phase 1** | Data Classification & Asset Inventory | `phase-1/` ([Executive Summary](index.md)) |
| **Phase 1** | STRIDE Threat Model & Trust Boundaries | `phase-1/` ([Executive Summary](index.md)) |
| **Phase 2** | Security Policies (`POL-01` to `POL-04`) | `phase-2/` ([Policies & Playbooks](policies.md)) |
| **Phase 2** | 4-Role RBAC & Fernet Field Encryption | `phase-2/src/data_protection.py`, `test_rbac.py`, `test_crypto.py` |
| **Phase 3** | Tamper-Evident SHA-256 Audit Logger | `phase-3/src/audit_logger.py`, `demo_audit_tampering.py` |
| **Phase 3** | Multi-Source SIEM Detector & SOC Playbooks | `phase-3/src/siem_detector.py` ([Monitoring & Detections](monitoring.md)) |
| **Phase 4** | Remediated Portal & Hardened Nginx Config | `phase-4/remediation/payroll_portal/app.py`, `nginx_hardened.conf` |
| **Phase 4** | Sprint 18 Retest Verification & Screenshot | `phase-4/remediation/verify_remediation.py`, `day18-remediation-verification.png` |
| **Phase 4** | Enterprise Risk Register (15 Risks) | `phase-4/docs/risk_register.xlsx` ([Risk Register](risk-register.md)) |
| **Phase 4** | Penetration Test Report (12 CVSS Findings) | `phase-4/docs/penetration_test_report.pdf` ([Pentest Report & Brief](reports.md)) |
| **Phase 4** | One-Page Executive Brief | `phase-4/docs/executive_brief.pdf` ([Pentest Report & Brief](reports.md)) |
| **Phase 4** | Two-Page Staff Awareness Guide | `phase-4/docs/staff_awareness_guide.pdf` ([Handover & Awareness](handover.md)) |
| **Phase 4** | Final Challenge: Nightly Audit & `security.txt` | `.github/workflows/nightly-security-audit.yml`, `audit_dependencies.py` |
| **Phase 4** | Live Aegis Security Hub (`v1.0.0`) | `https://aegis-shield-90zy.netlify.app/` (`phase-4/security-hub/`) |


---

# Aura Workforce Staff Security Awareness Guide

**Audience:** All Employees, Team Managers, and HR Staff ? Zenith Nova Technologies  
**Prepared by:** Saranya S, Security Engineering | **Version:** 1.0 (November 20, 2026)  

---

## Why Your Everyday Habits Protect Everyone's Payroll
Technical firewalls and encryption protect the Aura Workforce servers, but **attackers most often target people, not software**. A single fake payroll email or reused password can give an intruder access to employee records. Following four simple habits keeps your salary, tax details, and colleagues' data safe.

---

## 1. Spotting Phishing & Fake Payroll Emails
Attackers frequently send urgent messages pretending to be **HR, Payroll, IT Support, or the CEO**?especially right before payday or tax season.

* **Pause Before You Click:** Be suspicious of emails claiming *"Your salary account is suspended,"* *"Urgent tax form update required,"* or *"Verify your bank details within 2 hours."*
* **Check the Real Sender Address:** Look carefully at the domain after `@`. Attackers use look-alike domains (such as `@zenith-nova-payroll.com` instead of our official domain).
* **Hover Over Links First:** Move your mouse over any button or link without clicking to preview the real web address. Never enter your Aura Workforce password on an unfamiliar page.
* **Never Download Unexpected Attachments:** Do not open `.zip`, `.html`, `.exe`, or macro-enabled `.docm` files sent unexpectedly?even if the message appears to come from a coworker.

---

## 2. Creating Strong, Unique Passwords
If you reuse your personal email or shopping password at work, a breach on another website lets attackers log straight into your employee portal.

* **Use a Long Passphrase (14+ Characters):** Combine four unrelated random words plus a number and symbol (for example: `Mango-Lantern-River-48!`). Passphrases are far easier to remember and much harder to crack than short complex passwords.
* **One Unique Password Per Account:** Never reuse your Aura Workforce password on any personal site or outside service.
* **Use an Approved Password Manager:** Store your passwords in your company-approved password vault so you never have to write them on sticky notes or save them in unencrypted spreadsheets.
* **Never Share Credentials:** IT Support and HR will **never** ask for your password over email, chat, or phone.

---

## 3. Multi-Factor Authentication (MFA) ? Your Second Lock
Multi-Factor Authentication (MFA) adds a second verification step (such as a 6-digit authenticator app code or hardware security key) after your password. Even if someone steals your password, they cannot enter without your second factor.

* **Prefer Authenticator Apps or Security Keys:** Use an authenticator app (TOTP) or security key rather than SMS text messages whenever available.
* **Never Approve Mystery Prompts ("MFA Fatigue"):** If your phone pops up a login approval request when you are **not** actively logging into Aura Workforce, tap **Deny / It Wasn't Me** immediately and report it.
* **Keep Backup Codes Safe:** Store your one-time recovery codes in a secure offline location so you are not locked out if you replace your phone.

---

## 4. How & When to Report Something Suspicious
Reporting early?even if you are not 100% sure?stops small incidents before they spread. **You will never be blamed for reporting a false alarm.**

* **What to Report Immediately:**
  * You clicked a suspicious link or entered your password on a look-alike login page.
  * You received an unexpected MFA approval prompt or password-reset email you did not request.
  * You noticed unauthorized changes to your profile, bank details, or payslip history.
  * Your work laptop or phone is lost, stolen, or behaving unusually.
* **3-Step Reporting Procedure:**
  1. **Stop & Do Not Forward:** Do not forward suspicious attachments to coworkers or delete the email yet (security needs the headers).
  2. **Contact the Security Desk Immediately:** Email **`security-incident@zenithnova-sim.example`** or call the internal Security Hotline (**Ext. 4400**) with the subject line `[SUSPICIOUS ACTIVITY]`.
  3. **Change Your Password Right Away:** If you suspect your credentials were exposed, reset your Aura Workforce password immediately from a trusted device.

