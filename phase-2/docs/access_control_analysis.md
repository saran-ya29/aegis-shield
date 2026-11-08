# Day 6 — Access Control, Separation of Duties & Conflict Analysis

## 1. Dangerous Privilege Combinations (Toxic Roles) & Fixes

### Conflict 1: Payroll Batch Creation vs. Disbursement Approval
- **Dangerous Combination:** A single user or role holding both `create_payroll_batch` and `approve_payroll_batch`.
- **Inherent Risk:** An operator could create fictitious employee profiles (ghost workers) or inflate salary figures and unilaterally approve payouts to personal accounts without independent verification.
- **Enforced Fix:** Strict Separation of Duties (SoD). `HR` maintains operational entitlement to prepare and run draft batches (`create_payroll_batch = Yes`), while only `ADMIN` / Executive leadership holds sign-off authority (`approve_payroll_batch = Yes`). The matrix explicitly denies each role from performing the other's action.

### Conflict 2: User Account Administration vs. Audit Log Deletion
- **Dangerous Combination:** An administrator holding both `manage_user_accounts` (or `assign_security_roles`) and `delete_audit_logs`.
- **Inherent Risk:** A privileged user could illicitly elevate privileges, access restricted employee data, and delete audit trails to eliminate digital forensic evidence.
- **Enforced Fix:** Immutable, Write-Once Read-Many (WORM) audit logging. `delete_audit_logs` is set to `No` across all roles, including `ADMIN`. Administrative identity provisioning is audited independently, and log retention is managed by an isolated service account without interactive login.

### Conflict 3: Employee Profile Editing vs. Direct Financial Ledger Posting
- **Dangerous Combination:** An internal user holding both `edit_employee_profile` and `post_ledger_entries`.
- **Inherent Risk:** An insider could modify corporate bank routing numbers on an employee profile and directly post ledger balances to siphon corporate funds.
- **Enforced Fix:** Strict Least Privilege boundary. `post_ledger_entries` is set to `No` for all interactive human accounts (`ADMIN`, `HR`, `MANAGER`, `EMPLOYEE`). General ledger mutations are restricted exclusively to automated, programmatic system integrations utilizing signed API service tokens.

---

## 2. Day 5 Account Audit Verification & Alignment
- **Non-Interactive Service Accounts:** Remediated the Day 5 finding where service accounts (e.g., `svc_backup`) had interactive login rights. They are now segregated from standard human RBAC roles and barred from interactive terminal access.
- **Privilege Creep Correction:** Removed administrative entitlements from historical manager and developer accounts, resetting standard personnel to the `EMPLOYEE` baseline with `Own only` visibility.
- **PolicyPack Alignment:** Confirms full alignment with **POL-01** (Identity & Access Control) and **POL-03** (Restricted Data Protection).

---

## 3. Think for Yourself: Response to HR Manager
> **Prompt:** *The HR manager says they need Admin rights 'just in case'. Reply with three sentences.*

1. Under our Principle of Least Privilege and ISO 27001 access control baselines, administrative privileges cannot be granted based on speculative or emergency convenience.
2. Assigning full administrative access to business roles creates toxic privilege combinations that break mandatory Separation of Duties required for payroll and data privacy compliance.
3. If an exceptional operational need arises, we can provision a time-bounded, audited Just-In-Time (JIT) elevated access request subject to executive approval rather than permanent standing admin rights.