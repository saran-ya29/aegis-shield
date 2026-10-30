# Aegis Shield — Cryptographic Key Management & Data Protection Guide

- **Document Version:** 1.0.0
- **Standard Alignment:** NIST SP 800-57, ISO/IEC 27001 (A.10 Cryptography), Aura Policy POL-03 (Data Protection)
- **Scope:** Application-layer field encryption, key lifecycle management, and display masking for sensitive employee records.

---

## 1. Cryptographic Architecture & Algorithm Selection

Aegis Shield implements symmetric field-level encryption for high-risk attributes (such as compensation amounts and banking identifiers) before persisting them into storage:

- **Algorithm:** AES (Advanced Encryption Standard) in Cipher Block Chaining (CBC) mode with a 128-bit key.
- **Authentication & Integrity:** HMAC-SHA256 authenticated envelope (via the Fernet cryptographic specification).
- **Initialization Vectors (IV):** Cryptographically secure, unique, and unpredictable per-record IVs generated via `os.urandom()`, preventing ciphertext frequency analysis across identical plaintext values.
- **Tamper Protection:** Any unauthorized modification of the ciphertext or HMAC tag results in an immediate failure (`InvalidToken`) during decryption.

---

## 2. Key Lifecycle Management

### 2.1 Key Generation
- Cryptographic keys must be generated using high-entropy CSPRNG (Cryptographically Secure Pseudo-Random Number Generators).
- Raw keys must never be hardcoded in application repositories, configuration files, or Docker images.

### 2.2 Secure Storage & Access Separation
- **Production:** Keys must be stored in a dedicated Key Management Service (AWS KMS, Azure Key Vault, or HashiCorp Vault). Applications obtain short-lived access via IAM instance profiles.
- **Local / CI Environment:** Keys are injected dynamically via environment variables (`AEGIS_MASTER_KEY`) loaded at process runtime and excluded from `.gitignore`.

### 2.3 Key Rotation Lifecycle
1. **Scheduled Rotation:** Data encryption keys (DEKs) are rotated every **365 days**.
2. **Emergency Rotation:** Immediate rotation triggered within 1 hour upon detection of compromise, unauthorized access, or employee departure with key access.
3. **Envelope Encryption Workflow:**
   - A Master Key (Key Encryption Key / KEK) protects individual Data Encryption Keys (DEKs).
   - Re-encryption during rotation only requires decrypting and re-encrypting DEKs rather than re-encrypting petabytes of historical database rows.

### 2.4 Revocation and Secure Destruction
- Deprecated keys are marked `Decommissioned` but retained in read-only escrow until all associated archival backups expire.
- Permanent destruction is executed via cryptographic erasure (zeroization of key material in HSM/KMS).

---

## 3. Environment Segregation

| Environment | Key Source | Access Boundary | Audit Level |
|:---|:---|:---|:---|
| **Development / Local** | Ephemeral process environment variable | Developer workstation loopback | Local console |
| **Staging / Test** | Secret manager test vault | Isolated CI/CD service runner | Automated test logs |
| **Production** | FIPS 140-3 Level 3 Hardware Security Module (HSM) | Strict IAM role-based attestation | Immutable SIEM audit trails |

---

## 4. Field Masking & Least Privilege In Presentation

To prevent data leakage in UI logs and support dashboards, masking is applied at the application boundary prior to serialization:

1. **Bank Account Details:** Mask all characters except the last 4 alphanumeric digits (`******************6819`).
2. **Salary & Compensation:** 
   - Non-HR / General Employee views receive a static token: `$***,***`.
   - Privileged HR personnel view the decrypted, formatted amount: `$XX,XXX.XX`.

---

## 5. Think for Yourself: Encryption at Rest vs. Field-Level Application Encryption
> **Question:** *If the database already has encryption at rest enabled (e.g., TDE or EBS volume encryption), why do we need field-level encryption?*

Transparent Data Encryption (TDE) and storage-volume encryption only defend against physical theft or unauthorized mounting of the underlying disk hardware. Once the database engine boots and authenticates, all data is in plaintext to anyone with database query access, compromised SQL credentials, or SQL injection vulnerabilities.

Field-level application encryption ensures:
1. **Zero-Trust DB Layer:** Even if a database administrator, an attacker with SQL injection, or an unauthorized query dump extracts the database rows, sensitive fields remain encrypted ciphertexts without the application's KMS key.
2. **Defense in Depth:** Limits breach blast radius strictly to application processes holding authenticated IAM KMS decryption grants.