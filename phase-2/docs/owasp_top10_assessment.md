# Phase 2 — Day 9: OWASP Top 10 Web Security Assessment

- **Target Systems:** OWASP Juice Shop (`http://127.0.0.1:3000`) & DVWA (`http://127.0.0.1:8081`)
- **Assessment Scope:** Application Security Architecture & Vulnerability Analysis
- **Reference Standard:** OWASP Top 10 (2021)
- **Tester:** Internal Security Assessor (Aegis Shield)

---

## 1. OWASP Top 10 Categories (Plain Language Explanations)

1. **A01: Broken Access Control:** Flaws allowing users to act outside their intended permissions, enabling unauthorized access to records, horizontal user impersonation, or vertical privilege escalation.
2. **A02: Cryptographic Failures:** Inadequate data protection in transit or at rest, including legacy hashing algorithms, hardcoded keys, and lack of transport-layer security.
3. **A03: Injection:** Untrusted user input interpreted by an interpreter (SQL, NoSQL, OS command, LDAP) as executable syntax due to missing input sanitization and parameterization.
4. **A04: Insecure Design:** Architectural omissions, missing business logic safeguards, and lack of threat modeling during design phases that cannot be solved by implementation patches alone.
5. **A05: Security Misconfiguration:** Missing security hardening, default administrative accounts, verbose diagnostic error stacks, and missing protective HTTP headers.
6. **A06: Vulnerable and Outdated Components:** Reliance on outdated third-party open-source libraries, runtimes, or frameworks that contain publicly disclosed CVEs.
7. **A07: Identification and Authentication Failures:** Ineffective authentication workflows, weak password policies, absence of rate limiting/lockouts, and poor session token lifecycle management.
8. **A08: Software and Data Integrity Failures:** Applications accepting untrusted serialized objects, unverified software updates, or dependencies from unauthenticated sources without cryptographic integrity validation.
9. **A09: Security Logging and Monitoring Failures:** Insufficient logging of critical authentication and privilege changes, absence of centralized alerting, and failure to detect active anomalies.
10. **A10: Server-Side Request Forgery (SSRF):** Web endpoints fetching remote resources based on user-supplied URLs without restricting network boundaries, enabling internal subnet enumeration.

---

## 2. Assessment Test Plan Table

| Category | Target Endpoint / Scope | Assessment Methodology | Expected Secure State | Lab Status |
|:---|:---|:---|:---|:---|
| **A01: Broken Access Control** | `/rest/basket/{id}` | Modify sequential basket ID in API request | Returns HTTP 403 Forbidden | **Vulnerable (IDOR)** |
| **A02: Cryptographic Failures** | Backend DB (`Users` table) | Inspect password hash representation in storage | Adaptive salt + Argon2id/bcrypt | **Vulnerable (Legacy Hashing)** |
| **A03: Injection** | Product search API (`/rest/products/search`) | Supply database metacharacters into search input | Parameterized query; syntax neutralized | **Vulnerable (SQLi)** |
| **A04: Insecure Design** | Password Recovery Flow | Evaluate reset requirements and identity proofing | Cryptographic one-time token via email | **Vulnerable (Static Questions)** |
| **A05: Security Misconfiguration** | Global HTTP Headers | Analyze presence of CSP, HSTS, and frame protections | Strict security headers enforced | **Vulnerable (Missing Headers)** |
| **A06: Vulnerable Components** | `package.json` / Client bundles | Review software dependencies against NVD databases | Zero high/critical known CVEs | **Vulnerable (Outdated Libs)** |
| **A07: Identification Failures** | Login API (`/rest/user/login`) | Send repeated invalid authentication requests | HTTP 429 / Account lockout after 5 tries | **Vulnerable (No Lockout)** |
| **A08: Integrity Failures** | Review / Feedback upload | Test processing of unvalidated external payloads | Cryptographic validation / Schema check | **Vulnerable (Unvalidated Input)** |
| **A09: Logging Failures** | Authentication failure events | Inspect audit streams for failed access attempts | Structured, tamper-resistant log events | **Vulnerable (Silent Failures)** |
| **A10: SSRF** | URL proxy / File upload endpoints | Attempt loopback address resolution (`127.0.0.1`) | Network egress filtering blocks loopback | Not Found / Restricted |

---

## 3. Documented Security Findings (8 Verified Findings)

### Finding VULN-01: Insecure Direct Object Reference (IDOR) on Basket API (A01)
- **Target:** `GET /rest/basket/{id}`
- **Severity:** High
- **Description:** The shopping basket endpoint relies on predictable integer identifiers. Changing the identifier allows an authenticated user to view the basket data of any other user.
- **Impact:** Compromises data confidentiality by allowing customer order details and items to be accessed without authorization.
- **Remediation:** Enforce object-level authorization by validating that `session.userId == basket.ownerId` prior to querying and returning record data.

### Finding VULN-02: SQL Injection in Product Search Query (A03)
- **Target:** `GET /rest/products/search?q=`
- **Severity:** Critical
- **Description:** User input supplied to the search parameter is concatenated directly into an SQLite database query string without parameterization or escaping.
- **Impact:** An attacker can manipulate backend database queries, bypass authentication filters, and extract sensitive database contents including user credentials.
- **Remediation:** Implement parameterized queries (prepared statements) via the database driver or ORM layer.

### Finding VULN-03: Use of Deprecated Hashing Algorithm for Credentials (A02)
- **Target:** User credential persistence layer (`Users` table)
- **Severity:** High
- **Description:** User passwords are stored using unsalted MD5 hashes rather than modern cryptographic key-derivation functions.
- **Impact:** Stolen database snapshots can be rapidly cracked using precomputed rainbow tables or offline dictionary attacks.
- **Remediation:** Migrate stored credentials to Argon2id or bcrypt with an adaptive work factor (cost $\ge$ 12).

### Finding VULN-04: Cross-Site Scripting (DOM-based XSS) (A03)
- **Target:** Client-side search reflection context
- **Severity:** Medium
- **Description:** The client-side application renders user input directly into the Document Object Model via unsafe HTML rendering sinks without contextual output encoding.
- **Impact:** Enables execution of arbitrary client-side scripts, session token theft, and interface spoofing.
- **Remediation:** Use safe DOM manipulation APIs (such as `textContent`) and enforce a strict Content Security Policy (`script-src 'self'`).

### Finding VULN-05: Missing Baseline Security Headers and Server Information Leakage (A05)
- **Target:** Global HTTP response headers
- **Severity:** Low
- **Description:** Responses lack defensive headers (`Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`) and expose internal technology details via `X-Powered-By: Express`.
- **Impact:** Leaves client sessions vulnerable to clickjacking and aids attackers in targeted fingerprinting of backend versions.
- **Remediation:** Configure middleware (e.g., Helmet.js) to set standard defensive headers and disable the `X-Powered-By` header.

### Finding VULN-06: Outdated Third-Party Node.js Packages (A06)
- **Target:** Software bill of materials (SBOM) / dependencies
- **Severity:** High
- **Description:** The dependency tree includes third-party libraries containing publicly documented vulnerabilities (CVEs) across transitive dependencies.
- **Impact:** Attackers can leverage documented component weaknesses to trigger prototype pollution or denial-of-service conditions.
- **Remediation:** Implement automated dependency scanning tools (such as Dependabot, Snyk, or `npm audit`) in the CI/CD pipeline and enforce scheduled dependency patching.

### Finding VULN-07: Unrestricted Credential Guessing on Login (A07)
- **Target:** `POST /rest/user/login`
- **Severity:** High
- **Description:** The authentication endpoint lacks rate-limiting controls and progressive delays, permitting unlimited automated login attempts against account identifiers.
- **Impact:** Enables large-scale automated credential stuffing and brute-force password discovery.
- **Remediation:** Deploy IP and account-based rate limiting (HTTP 429), enforce temporary account locks after 5 consecutive failures, and introduce adaptive challenge-response mechanisms.

### Finding VULN-08: Insecure Account Recovery via Static Security Questions (A04)
- **Target:** `POST /rest/user/reset-password`
- **Severity:** High
- **Description:** Password resets rely on static, guessable security question answers without requiring out-of-band email verification or multi-factor confirmation.
- **Impact:** An attacker who discovers personal background details can take over accounts unilaterally.
- **Remediation:** Deprecate security questions; issue time-limited, cryptographically random reset tokens via verified email addresses.

---

## 4. Think for Yourself: Most Dangerous Top 10 Category for Payroll Systems
> **Question:** *Which OWASP Top 10 category would be the most dangerous for a payroll application? Why?*

**Broken Access Control (A01)** is the most catastrophic category for an enterprise payroll system.

Payroll platforms depend entirely on strict organizational boundaries:
- Individual employees must only view their own compensation records.
- Department managers should only inspect aggregated team budgets.
- Payroll operators draft disbursement batches, while separate executive authorities authorize final payment execution (Separation of Duties).

If Broken Access Control exists:
1. **Confidentiality:** Flaws like Insecure Direct Object References (IDOR) allow any employee or external threat actor to view executive salaries, tax identifiers, and banking details.
2. **Integrity & Fraud:** Flaws in functional authorization allow operators to modify their own compensation amounts, alter routing numbers, or approve their own disbursement batches.
3. **Blast Radius:** While technical vulnerabilities like SQL injection can often be defended globally with parameterized libraries, access control logic is unique to organizational business rules and cannot be solved with generic middleware. Any failure in access enforcement directly translates to financial fraud and regulatory breach.