# Aura Workforce: STRIDE Threat Model

## 1. System Architecture & Trust Boundaries (Data-Flow Diagram)

```mermaid
flowchart TD
    subgraph TB_Public["Trust Boundary 1: Untrusted Public Internet"]
        User["End User / Browser Client"]
    end

    subgraph TB_DMZ["Trust Boundary 2: Application Services (Company Network / Internal VPC)"]
        WebApp["Web App Frontend (Nginx / React)"]
        APIGW["REST API Gateway (Node / Python)"]
        AIService["AI Layer (Fair Pay / Insights Engine)"]
        Dashboard["Executive Dashboard Service"]
    end

    subgraph TB_Core["Trust Boundary 3: Secure Core Data Tier (Database Tier / Isolated)"]
        DB[("Central Database (11 Tables)")]
        PayrollEngine["Payroll Calculation Engine"]
        Ledger["General Ledger Service"]
    end

    User -->|"Arrow 1: HTTPS / Auth Credentials"| WebApp
    WebApp -->|"Arrow 2: Bearer JWT / API Requests"| APIGW
    APIGW -->|"Arrow 3: Read/Write Employee & Leave Data"| DB
    APIGW -->|"Arrow 4: Trigger Monthly Pay Run"| PayrollEngine
    PayrollEngine -->|"Arrow 5: Fetch Salaries, Deductions, LOP"| DB
    PayrollEngine -->|"Arrow 6: Post Salary Debits & Credits"| Ledger
    Ledger -->|"Arrow 7: Persist Journal Entries"| DB
    APIGW -->|"Arrow 8: Send Employee Features for Fair Pay"| AIService
    AIService -->|"Arrow 9: Return Parity Suggestions"| APIGW
    APIGW -->|"Arrow 10: Financial & HR Metrics Query"| Dashboard
