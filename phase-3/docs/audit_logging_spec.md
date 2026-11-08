# AS-13: Audit Logging Design & Tamper-Evident Architecture Specification

## 1. Executive Summary & Purpose

The Aegis Shield Audit Logging subsystem provides an immutable, cryptographically verifiable record of all sensitive operations within Aura Workforce. Designed to protect financial and identity integrity, the subsystem tracks payroll changes, salary lookups, privilege alterations, and authentication events. Through SHA-256 hash chaining, any modification, deletion, or backdating of historical records is mathematically detected during automated integrity audits.

---

## 2. Relational Schema & Event Structure

Audit events are persisted to an isolated database (`audit_log` table) structured to answer the fundamental forensic questions: **Who**, **What**, **When**, **From Where**, and **Before/After State**.

```sql
CREATE TABLE audit_log (
    sequence_id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    actor_id TEXT NOT NULL,
    actor_role TEXT NOT NULL,
    action TEXT NOT NULL,
    resource_type TEXT NOT NULL,
    resource_id TEXT NOT NULL,
    ip_address TEXT NOT NULL,
    status TEXT NOT NULL,
    before_state TEXT,
    after_state TEXT,
    prev_hash TEXT NOT NULL,
    record_hash TEXT NOT NULL
);
```

## 3. Cryptographic Hash Chaining Mechanism

To guarantee non-repudiation and prevent undetected modification by database administrators or compromised services:

1. **Genesis Seed:** The initial record (Sequence #1) links to a fixed 64-character genesis hash:

   `0000000000000000000000000000000000000000000000000000000000000000`

2. **Canonical Hash Derivation:** Each record calculates its signature across a pipe-delimited canonical string:

   $$\text{Canonical String} = \text{seq} \parallel \text{timestamp} \parallel \text{actor} \parallel \text{role} \parallel \text{action} \parallel \text{res\_type} \parallel \text{res\_id} \parallel \text{ip} \parallel \text{status} \parallel \text{before} \parallel \text{after} \parallel \text{prev\_hash}$$

   $$\text{record\_hash} = \text{SHA-256}(\text{Canonical String})$$

3. **Chain Linkage:** Record $N$ references $\text{record\_hash}_{N-1}$ as its `prev_hash`.

4. **Integrity Verification:** The `verify_integrity()` function iterates linearly from sequence 1 through $N$. It verifies both backward pointers and recomputes the SHA-256 hash against current cell contents. Any deviation halts validation and pinpoints the exact sequence ID.

## 4. Sensitive Data Sanitization Policy

Under data privacy standards (including India's Digital Personal Data Protection Act and ISO/IEC 27001), raw secrets and sensitive authentication tokens must never be written to audit logs.

- **Prohibited Attributes:** Passwords, API secrets, cryptographic session tokens, credit card numbers/CVVs, and government identifiers (e.g., Aadhaar, SSN).
- **Automated Redaction:** The engine passes `before_state` and `after_state` payloads through `sanitize_payload()` prior to serialization. Matching keys are automatically transformed to `[REDACTED]`.

## 5. Insider Threat Case Study: Unauthorized Salary Adjustment

### Scenario Description

A rogue payroll administrator (`HR-ADM-009`) accessed the payroll subsystem from IP `10.0.4.12` and modified employee compensation for `EMP-1042` without executive sign-off:

- **Recorded Event:**
  - **Sequence:** #3
  - **Action:** `UPDATE_SALARY`
  - **Target:** `EMP-1042`
  - **Before State:** `{"grade": "L3", "net_pay": 4500.00}`
  - **After State:** `{"grade": "L5", "memo": "Unapproved off-cycle adjustment", "net_pay": 12500.00}`
  - **Recorded Hash:** `daa343cfaeff...`

### Tamper Simulation & Detection

To conceal the unauthorized increase, the insider accessed the database backend directly and modified Sequence #3's `after_state` to portray a normal cost-of-living increase (`net_pay: 4700.00`).

- **Verification Result:**

```text
[!] Phase 4: Re-Verifying Chain Integrity (Post-Tampering)...
Chain Status: TAMPERING DETECTED [SUCCESS]
Security Alert: Data tampering detected at Sequence #3: Payload altered.
Recomputed f5db611f7ba9... does not match recorded daa343cfaeff...
Compromised Sequence ID: #3
```

Because the attacker could not update the record hash without breaking Sequence #4's `prev_hash` pointer, the anomaly was exposed.

## 6. Retention & Storage Architecture

- **Hot Storage (0–90 Days):** Real-time transactional database with indexing on `actor_id` and `action`. Queried by SOC teams and real-time detection pipelines.
- **Warm Storage (91–365 Days):** Compressed columnar Parquet files stored with cryptographic verification manifests.
- **Cold Storage (1 Year–7 Years):** WORM (Write Once, Read Many) cloud object storage with Object Lock (immutability compliance mode) enabled to meet statutory tax, financial, and employment record retention obligations.