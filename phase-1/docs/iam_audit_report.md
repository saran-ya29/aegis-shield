# Aura Workforce: Identity & Access Management (IAM) Account Audit Report

## 1. Executive Summary & Audit Scope
* **Audit Date:** 2026-10-22
* **Target Environment:** Aura Workforce Enterprise Identity Store (`users` table, Active Directory, AWS IAM)
* **Objective:** Identify accounts exhibiting least privilege violations, dormant or orphaned status, missing Multi-Factor Authentication (MFA), and toxic role combinations.
* **Audit Methodology:** Evaluated all active user identities against the newly established RBAC matrix (`docs/rbac_matrix.csv`), POL-01 (Access Control), and POL-02 (Password & MFA Policy).

---

## 2. Think for Yourself: Account Disabling vs. Account Deletion

> **Why is immediately deleting an employee's account often riskier than disabling it?**
>
> 1. **Broken Forensic Lineage & Audit Trails:** Relational database records, commit histories, sign-off approvals, and audit logs frequently rely on Foreign Key relationships pointing to the user's unique identifier (`user_id`). Deleting an account can cause cascading deletions across historical financial transactions or set foreign keys to `NULL`, destroying non-repudiation and forensic evidentiary chains during incident investigations.
> 2. **Orphaned Scheduled Jobs & Dependencies:** Departing employees may own automated API integrations, scheduled cron jobs, database migration scripts, or cloud service tokens. Outright deletion causes sudden production outages that are difficult to trace, whereas disabling immediately blocks interactive interactive login while leaving ownership structures intact for planned migration.
> 3. **Accidental De-provisioning Reversibility:** If an employee's departure date is miscalculated, suspended pending HR review, or an error occurs during batch sync, a disabled account can be reinstated instantly with intact permissions, while a deleted account loses access-control lists, group memberships, and encryption keys.

---

## 3. Account Inventory & Vulnerability Findings

| User ID | Username / Account Name | Assigned Role | Last Login | MFA Status | Identified Risks & Policy Violations | Recommended Remediation Action |
|---|---|---|---|---|---|---|
| `USR-001` | `alex.admin@aura.io` | Super Admin | 2026-10-21 | Enabled (FIDO2) | None; conforms to administrative baseline. | Maintain quarterly access review. |
| `USR-004` | `priya.hr@aura.io` | HR Specialist | 2026-10-20 | Enabled (TOTP) | Has direct SQL read permissions to production database schema. | Revoke direct database listener access; enforce access solely through the HR API Gateway. |
| `USR-012` | `devops-deploy-svc` | Admin / Deployer | 2026-10-22 | Disabled (API Key) | Service account holds broad `Admin` rights; API key has not rotated in 410 days (violates POL-04). | Restrict role to CI/CD pipeline scope; rotate API key immediately; enforce 90-day rotation. |
| `USR-019` | `shared_finance_ops` | Finance Specialist | 2026-10-18 | Disabled | Shared generic account used by 3 team members; complete violation of non-repudiation (POL-02). | Deprecate account immediately; issue individual named accounts with personal TOTP tokens. |
| `USR-027` | `mark.contractor@partner.com` | Developer | 2026-06-14 | Enabled (SMS) | Dormant account (inactive for 130 days); uses insecure SMS OTP (violates POL-01 and POL-02). | Disable account immediately; review contractor engagement status; update policy to block SMS OTP. |
| `USR-031` | `elena.finance@aura.io` | Finance Lead | 2026-10-22 | Enabled (TOTP) | Holds both "Run Payroll" and "Approve Payroll Run" permissions (violates Separation of Duties). | Segregate duties: retain "Run Payroll" and delegate approval sign-off exclusively to Executive leadership. |
| `USR-045` | `test_sandbox_user` | Super Admin | 2026-04-02 | Disabled | Orphaned test account left in production with elevated permissions. | Terminate and purge from production directory. |

---

## 4. Key Remediation Roadmap

1. **Immediate Actions (Within 24 Hours):**
   * Disable accounts `USR-027` (dormant contractor) and `USR-045` (orphaned sandbox admin).
   * Terminate `shared_finance_ops` (`USR-019`) and issue distinct named credentials to authorized operators.
2. **Short-Term Actions (Within 7 Days):**
   * Enforce Separation of Duties on `USR-031` by revoking dual pay-run initiation and approval entitlements.
   * Strip direct database access from HR account `USR-004`.
   * Rotate the long-lived credential for service account `USR-012` and restrict its permissions strictly to deployment infrastructure.
3. **Long-Term Governance (Within 30 Days):**
   * Implement automated Identity Governance and Administration (IGA) jobs to flag accounts inactive for >90 days.
   * Completely decommission SMS-based second factors in favor of hardware-bound or app-based TOTP.