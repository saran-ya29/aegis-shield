# Justification for the 20 Hardest Classification Decisions

| # | Table | Column Name | Sensitivity Level | Personal Data? | Authorized Roles | Technical Protection Needed | Decision Rationale |
|---|---|---|---|---|---|---|---|
| 1 | `employees` | `date_of_birth` | Restricted | Yes | HR Ops, Statutory Benefits | AES-256 at rest, UI masking, audit trails | Primary verification anchor; high identity theft risk. |
| 2 | `employees` | `career_gap_months` | Confidential | Yes | HR Analytics, Fair Pay Auditors | RBAC, exclusion from model training | Direct input vector for algorithmic wage bias and discrimination; personal career history. |
| 3 | `employees` | `exit_reason` | Confidential | Yes | HR Directors, Legal & Compliance | Strict read-only ACLs | Post-outcome information containing sensitive workplace relations notes; target leakage risk. |
| 4 | `employees` | `commute_distance_km` | Confidential | Yes | Facilities, Transport Operations | Tokenization, aggregate reporting only | Quasi-identifier that can be correlated with mapping tools to estimate home address. |
| 5 | `users` | `mfa_enabled` | Restricted | No | SecOps, Identity Admins | Read-only API, alerts on status toggling | Flagging an account with `mfa_enabled = N` provides attackers with targeted low-hanging fruit. |
| 6 | `users` | `password_policy_note` | Internal | No | DevOps, Application Engineers | Standard repository version control | Metadata detailing hashing scheme (bcrypt); architectural details must not be public. |
| 7 | `users` | `last_login_at` | Internal | Yes | SecOps, Identity Engineers | Centralized SIEM ingestion, read-only API | Identifies dormant accounts; reveals operational schedules and employee routines. |
| 8 | `salary_revisions` | `previous_annual_fixed` | Restricted | Yes | Payroll Lead, CFO, Compensation Head | Column-level encryption, segregated schema | Historical compensation disclosure leads to severe internal friction and poaching risks. |
| 9 | `salary_revisions` | `revision_reason` | Confidential | Yes | Department Heads, HR Lead | Role-based gating, access logging | Delineates disciplinary actions, performance bumps, or retention tweaks. |
| 10 | `performance_reviews` | `performance_rating` | Confidential | Yes | Direct Manager, Employee, HRBP | Field-level ACLs, update logging | Impacts career trajectory; unauthorized exposure harms workplace trust. |
| 11 | `leave_requests` | `reason` | Restricted | Yes | Direct Manager, Medical Specialist | Field encryption, retention limits, UI masking | Frequently reveals private medical conditions, bereavement, or family circumstances. |
| 12 | `leave_requests` | `leave_type_code` | Confidential | Yes | Reporting Manager, HR Leave Admin | Role-based visibility | Codes like `ML` (maternity) or `SL` (sick) reveal sensitive health or domestic status. |
| 13 | `payroll_items` | `net_pay` | Restricted | Yes | Employee, Payroll Lead, Banking API | Field encryption, TLS 1.3, signed payment payloads | Exact take-home liquidity of an individual; critical confidential financial data. |
| 14 | `payroll_items` | `tds` | Restricted | Yes | Tax Compliance Officer, Employee | Encrypted export channels, immutable logging | Allows precise reverse-engineering of total personal income and investments. |
| 15 | `payroll_items` | `employer_cost` | Restricted | Yes | Finance Leadership, Executive Committee | Column-level DB access controls, encryption | Enterprise financial liability data; internal exposure compromises compensation structuring. |
| 16 | `clients` | `payment_behaviour` | Confidential | No | Credit Risk Team, Accounts Receivable, CFO | RBAC, client-isolated partition | Internal subjective financial scoring; external exposure risks commercial reputation. |
| 17 | `clients` | `gst_registration` | Internal | No | Billing Team, Sales Operations | Standard DB access controls | While accessible on public registries, aggregation with internal client records requires control. |
| 18 | `invoices` | `balance_due` | Confidential | No | Accounts Receivable, Finance Controllers | TLS in transit, database row-level security | Highlights client liquidity issues and bad debt exposure. |
| 19 | `expenses` | `bill_reference` | Internal | No | Accounts Payable, Internal Audit | Secure object storage ACLs | Directly links transaction metadata to uploaded receipt scans for audit trails. |
| 20 | `expenses` | `payment_ledger_entry_id` | Internal | No | General Ledger Accountants, ERP Sync Service | Database foreign key integrity rules | Internal accounting linkage between expense approval and bank ledger entry. |
