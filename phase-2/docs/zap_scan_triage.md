# Phase 2 — Day 10: Automated DAST Scan Triage & Remediation Plan

- **Target System:** OWASP Juice Shop (`http://aegis-shield-juice-shop-1:3000`)
- **Scan Type:** Dynamic Application Security Testing (DAST) Baseline Scan
- **Tooling:** OWASP ZAP (`ghcr.io/zaproxy/zaproxy:stable`)
- **Scan Outcome:** 61 Rules Passed, 0 Failures, 7 Warnings Flagged
- **Framework Alignment:** OWASP Top 10, NIST SP 800-115, Aura Workforce Security Standards

---

## 1. Executive Summary

An automated DAST baseline scan was executed against the local lab environment to evaluate external attack surface exposure, protocol-level defenses, and runtime response headers. Automated scanners excel at identifying missing HTTP headers and known signature patterns, but require manual triage to eliminate false alarms and prioritize critical operational risks.

---

## 2. Automated Scan Findings & Triage Matrix

| Alert Description | Scanner Severity | Triage Status | Technical Justification & Operational Risk |
|:---|:---|:---|:---|
| **Content Security Policy (CSP) Header Not Set [10038]** | Medium (Warn) | **True Positive** | The application fails to return a `Content-Security-Policy` header on root and documentation endpoints. Without CSP restrictions, client browsers lack defense-in-depth against inline script execution and data exfiltration when Cross-Site Scripting (XSS) occurs. |
| **Cross-Origin-Embedder-Policy Header Missing [90004]** | Low (Warn) | **True Positive** | Endpoints lack COEP headers, meaning the browser will load cross-origin resources without explicit origin grants. While lower risk in an isolated intranet app, it should be set to protect against side-channel leaks (e.g., Spectre). |
| **Deprecated Feature Policy Header Set [10063]** | Low (Warn) | **True Positive** | The backend emits legacy `Feature-Policy` directives instead of modern `Permissions-Policy` headers. Obsolete header directives are ignored by newer browsers, resulting in unenforced browser permission restrictions. |
| **Cross-Domain Misconfiguration [10098]** | Low (Warn) | **False Positive** | Flagged on static public web assets (`favicon_js.ico`, `styles.css`, scripts). Serving public stylistic and graphic assets across origins does not expose sensitive session tokens, business logic, or customer PII. |
| **Dangerous JS Functions [10110]** | Low (Warn) | **True Positive** | Client-side bundles (`chunk-Cv2YgWUq.js`, `main.js`) reference sinks such as `eval()` or unvalidated DOM injection routines. Increases client-side attack surface and necessitates strict script execution policies. |
| **Storable and Cacheable Content [10049]** | Informational (Warn) | **False Positive** | Flagged on public static route assets (`robots.txt`, bundle scripts). Caching non-sensitive front-end build assets is standard performance optimization and poses no data leakage risk. |
| **Modern Web Application [10109]** | Informational (Warn) | **Informational** | Flags that the target is a Single Page Application (SPA) driven by client-side JavaScript routing. This is architectural context for the scanner rather than an actionable vulnerability. |

---

## 3. Prioritized Remediation Plan

1. **Immediate Remediation (Within 24 Hours):**
   - Implement `helmet` middleware in the Express application layer to enforce baseline HTTP security headers globally:
     - `Content-Security-Policy: default-src 'self'; script-src 'self'; object-src 'none';`
     - `Permissions-Policy: geolocation=(), camera=(), microphone=()`
     - `Cross-Origin-Embedder-Policy: require-corp`
     - `X-Frame-Options: DENY`
     - `X-Content-Type-Options: nosniff`

2. **Short-Term Code Hardening (Next Sprint):**
   - Audit client-side scripts to replace dynamic evaluation sinks with type-safe parsing functions.
   - Restrict cache-control headers (`Cache-Control: no-store, private`) exclusively for authenticated API routes (`/api/` and `/rest/`).

---

## 4. Think for Yourself: Automated Scanners vs. Manual Penetration Testing
> **Question:** *Why can't automated vulnerability scanners completely replace manual penetration testing?*

Automated DAST scanners rely on pattern matching, regex heuristics, and known vulnerability signatures. While efficient at auditing missing security headers, obsolete libraries, and simple reflection bugs across thousands of pages, automated scanners are fundamentally limited:

1. **Blindness to Business Logic Flaws:** Automated tools cannot understand organization-specific domain rules. For example, a scanner cannot discern that an employee submitting a payroll modification for their own user ID is a severe violation, provided the endpoint returns an HTTP 200 OK.
2. **Multi-Step Context & Separation of Duties:** Vulnerabilities spanning complex workflows (e.g., initiating a batch under one role and bypassing dual-control approval via another) require intent-driven orchestration that fuzzers cannot plan.
3. **High Signal-to-Noise Ratio:** Automated scans generate false positives on harmless static files (e.g., flagging cache headers on public CSS files) while missing deep logical flaws hidden behind complex stateful interactions.

Automated scanners provide a critical baseline filter for hygiene, but human-led manual verification remains essential for contextual authorization and business integrity.