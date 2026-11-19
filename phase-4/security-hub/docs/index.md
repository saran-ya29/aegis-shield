# Aegis Security Hub — Executive Summary

**Prepared by:** Saranya S | **Target System:** Aura Workforce HR & Payroll Platform (Zenith Nova Technologies Simulation)

!!! warning "Fictional Training Data & Safe Disclosure Notice"
    All company names, employee records, payroll figures, log entries, and network identifiers referenced across this Security Hub represent **fictional training data** generated for the Aegis Shield cybersecurity engineering capstone. No real personal data, production credentials, live keys, or weaponized exploit payloads are published here. The vulnerable testing lab remains strictly bound to `127.0.0.1` (localhost) and is never exposed to the public internet.

---

## Executive Posture Overview

Across Phases 1 through 4 of the Aegis Shield engagement, we assessed the **Aura Workforce** HR and payroll platform across data governance, access control, cryptography, application security, and security operations. Testing combined STRIDE threat modeling, 4-role RBAC enforcement, Fernet field-level encryption, OWASP ZAP dynamic scanning, Bandit/Semgrep/Gitleaks static analysis, and a multi-source SIEM correlation pipeline. Primary findings centered on SQL injection, broken object-level authorization (IDOR), repository secret hygiene, insider bulk-export risks, and cross-site scripting (XSS), alongside perimeter header hardening. Tamper-evident SHA-256 audit hash chaining, field-level encryption, and 13 SIEM detection rules are active, and all **Top 5 Critical/High findings (`F-01` to `F-05`) have now been remediated and verified closed in Sprint 18** with side-by-side retest evidence.

---

## Static Hosting Comparison

| Platform | Price | Free Tier Limits | Ease of Setup | Suitability for Security Hub |
| :--- | :--- | :--- | :--- | :--- |
| **GitHub Pages** | **Free** (Public repos) | 1 GB site size, 100 GB/month bandwidth, 10 builds/hour | **High** — Native GitHub Actions integration directly from `main` | **Selected:** Zero cost, automatic redeployment on `git push`, built-in HTTPS (`github.io`) |
| **Netlify** | **Free** (Starter) | 100 GB/month bandwidth, 300 build minutes/month | **High** — Auto-detects MkDocs via `mkdocs build` | Strong alternative with instant deploy previews |
| **Vercel** | **Free** (Hobby) | 100 GB/month bandwidth, non-commercial use | **Medium** — Requires custom Python build command config | Better suited for JS/Next.js apps than Python MkDocs |
| **Small Cloud VPS** | ~$5–$10/month | 1 vCPU, 1–2 GB RAM, manual OS/TLS patching | **Low** — Requires Nginx, Certbot, firewall maintenance | Unnecessary for static docs; reserved for live SIEM stacks |

**Monitoring Hosting Note:** Because running a full 24/7 SIEM ingestion stack on a local workstation consumes continuous RAM/CPU, this Hub publishes **sanitized detection screenshots alongside reproducible Python correlation scripts** (`phase-3/src/siem_detector.py`) rather than exposing a live monitoring endpoint publicly.

---

## Sensitive-Content Governance & Reflection

### Three Items Never Published (Even in a Fictional Project)
1. **Live Cryptographic Keys, API Tokens, or Cloud Credentials:** Even in a training repo, publishing real or reusable secret keys risks automated credential scraping bots hijacking accounts or cloud quotas within seconds.
2. **Weaponized Exploit Payloads or Unpatched Public Lab URLs:** Hosting a live vulnerable target or copy-paste attack scripts turns a defensive portfolio into an active attack surface or malware distribution vector.
3. **Real Personally Identifiable Information (PII) or Production Network Maps:** Publishing real employee names, phone numbers, tax IDs, or internal IP schemas violates privacy laws (DPDP Act 2023 / GDPR) and provides reconnaissance blueprints to threat actors.
