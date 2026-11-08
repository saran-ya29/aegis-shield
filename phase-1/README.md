# Aegis Shield

Aegis Shield is an enterprise security engineering baseline and defensive governance architecture developed for Zenith Nova Technologies to safeguard their core Aura Workforce human resources and payroll platform. Designed for internal security teams, compliance officers, and platform engineers, this project establishes rigorous data protection standards, threat modeling frameworks, verifiable policy controls, isolated local laboratory infrastructure, and least-privilege Role-Based Access Control (RBAC) to protect sensitive employee records and financial compensation transactions from unauthorized disclosure and tampering.

---

## Live Demo

Because this environment contains deliberately vulnerable applications for defensive testing, the services are intentionally **not deployed to the public internet** to comply with responsible disclosure and safe harbor practices. 

The lab is provisioned locally and restricted strictly to host loopback interfaces:
* **OWASP Juice Shop (Web Target):** `http://127.0.0.1:3000/#/`
* **DVWA (Vulnerability Lab):** `http://127.0.0.1:8081/login.php`

---

## Features

* **4-Tier Data Classification:** Comprehensive sensitivity mapping across 11 relational schema tables (`Restricted`, `Confidential`, `Internal`, `Public`), defining field-level AES-256 encryption and dynamic data masking for financial compensation.
* **STRIDE Threat Register & DFD:** Architectural Level-1 Data Flow Diagram crossing 3 distinct trust boundaries, mapping 30 discrete threat vectors and prioritizing the Top 10 critical vulnerabilities (including Insecure Direct Object Reference / IDOR).
* **Testable Security Policy Pack:** 10 codified governance policies (POL-01 through POL-10) with machine-verifiable operational metrics covering access control, credential complexity, breach screening, cryptography, and incident response SLAs.
* **Hardened Local Laboratory:** Multi-container testing environment configured via Docker Compose, isolated strictly to loopback (`127.0.0.1`) to prevent subnet exposure.
* **IAM Entitlement Audit & RBAC Matrix:** 15-operation permission matrix enforcing strict Separation of Duties (SoD) between HR payroll generation and executive sign-off, alongside remediation of dormant contractor and shared accounts.

---

## Tech Stack

* **Containerization & Orchestration:** Docker, Docker Compose
* **Testing Targets & Databases:** OWASP Juice Shop, Damn Vulnerable Web Application (DVWA), MariaDB
* **Security & Modeling Frameworks:** Microsoft STRIDE Methodology, OWASP Top 10, Role-Based Access Control (RBAC)
* **Scripting & Tooling:** Windows PowerShell, Git CLI, Netstat / TCP Socket Analyzers
* **Documentation & Data Schemas:** Markdown, CSV, Mermaid.js Architecture Diagrams

---

## Run It Locally

Follow these numbered steps to run the repository and laboratory on your local machine:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/saran-ya29/aegis-shield.git
   cd aegis-shield
   ```

2. **Verify Docker Desktop / Engine is running:**
   ```powershell
   docker --version
   docker compose version
   ```

3. **Deploy the isolated security laboratory:**
   ```powershell
   docker compose -f docker-compose.lab.yml up -d
   ```

4. **Verify container status:**
   ```powershell
   docker compose -f docker-compose.lab.yml ps
   ```

5. **Confirm network loopback isolation:**
   ```powershell
   netstat -ano | findstr "3000 8081"
   ```
   *(Ensure listeners display `127.0.0.1:3000` and `127.0.0.1:8081` with zero bindings to `0.0.0.0`)*

6. **Access the targets in your browser:**
   * Open `http://127.0.0.1:3000` to interact with OWASP Juice Shop.
   * Open `http://127.0.0.1:8081/setup.php` to initialize the DVWA MariaDB database, then log in using default credentials (`admin` / `password`).

7. **Tear down the lab when finished:**
   ```powershell
   docker compose -f docker-compose.lab.yml down
   ```

---

## Architecture

The diagram below illustrates the Level-1 Data Flow and three architectural trust boundaries safeguarding Aura Workforce:

```mermaid
graph LR
    subgraph TB1 ["Trust Boundary 1: Public Perimeter"]
        Client["Employee / Public Browser"]
    end

    subgraph TB2 ["Trust Boundary 2: Application Tier"]
        WAF["Reverse Proxy / WAF"]
        API["Aura Workforce API Server"]
        RBAC["RBAC & Session Enforcer"]
    end

    subgraph TB3 ["Trust Boundary 3: Data Vault"]
        DB[(PostgreSQL / MariaDB)]
        Vault[(KMS & Audit Logs)]
    end

    Client -- "HTTPS / TLS 1.3" --> WAF
    WAF --> API
    API --> RBAC
    RBAC -- "Validated Auth Token" --> DB
    API -- "Write-Once Telemetry" --> Vault
```

---

## How I Verified It Works

* **Network Boundary Socket Validation:** Ran active socket sweeps via `netstat -ano` confirming ports `3000` and `8081` are strictly bound to `127.0.0.1`, guaranteeing no network interface leakage to external LAN devices.
* **Target Application & DB Initialization:** Verified Juice Shop HTTP response codes and executed DVWA database initialization checks via `/setup.php`, confirming database table creation and query execution.
* **IAM Policy & Entitlement Consistency:** Cross-verified the 15-entitlement RBAC matrix against directory audit logs to confirm dual-control compliance and identify over-privileged accounts.
* **Version Control & Tagging:** Maintained a clean commit history for Days 1 through 5 on branch `main`, successfully pushed evidence screenshots under `evidence/`, and verified release tag `phase-1`.

---

## Limitations and What I Would Do Next

### Current Limitations
* **Static Defense Scope:** Phase 1 focused strictly on architectural baselines, threat modeling, governance policies, and deployment containment. Dynamic offensive exploit runs have not yet been executed.
* **Mock Schema Environment:** Data classification and RBAC matrices were developed against representative HR/payroll schemas rather than connected production enterprise directories (e.g., Active Directory / Okta).

### What I Would Do Next (Phase 2 Roadmap)
1. **Dynamic Vulnerability Assessment:** Execute targeted black-box and grey-box security tests against the local Juice Shop and DVWA instances.
2. **STRIDE Threat Validation:** Actively simulate the top-ranked threats (IDOR/BOLA on salary endpoints and injection flaws) to capture live attack payloads.
3. **Defensive Patching & SIEM Rules:** Author code-level input validation fixes and craft custom detection rules for reverse proxy and SIEM log monitoring.
## Disclaimer
All employee names, compensation records, tax numbers, and accounts used across this repository are entirely fictional and generated strictly for academic and security evaluation purposes.
