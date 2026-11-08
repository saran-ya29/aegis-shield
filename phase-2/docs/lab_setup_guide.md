# Isolated Security Testing Lab: Setup Guide & Verification

## 1. Ethical & Legal Rules of Security Testing
Testing or scanning computer systems, applications, or network infrastructure without explicit, documented authorization is illegal under computer misuse legislation (including Section 43/66 of the Indian Information Technology Act 2000, the UK Computer Misuse Act 1990, and the US Computer Fraud and Abuse Act 1986). 

* **Lack of Authorization Equals Cybercrime:** Probing an external system—even with benign intent or without causing downtime—constitutes unlawful access and unauthorized reconnaissance.
* **Collateral Risk:** Running active exploits or vulnerability scanners against shared or third-party environments can disrupt critical business operations, corrupt data integrity, or expose private personal records.
* **Safe Harbor Principle:** Legitimate penetration testing and vulnerability assessments must only occur against systems where you hold direct ownership or explicit, written authorization (such as an established Bug Bounty Program policy or engagement Statement of Work).

---

## 2. Lab Architecture & Local Isolation Diagram

The lab containers run in Docker and are bound strictly to the host loopback interface (`127.0.0.1`), ensuring zero exposure to the local Wi-Fi or LAN.

```mermaid
flowchart TD
    subgraph Host_Machine["Host Workstation (Your Machine)"]
        Browser["Local Browser / Tools (ZAP, Burp, Nmap)"]
        Loopback["Loopback Interface (127.0.0.1)"]
        
        subgraph Docker_Engine["Docker Engine (Isolated Virtual Network)"]
            JuiceShop["OWASP Juice Shop Container (:3000)"]
            DVWA["DVWA Container (:80)"]
        end
        
        Browser -->|"Accessible: [http://127.0.0.1:3000](http://127.0.0.1:3000)"| Loopback
        Browser -->|"Accessible: [http://127.0.0.1:8081](http://127.0.0.1:8081)"| Loopback
        Loopback -->|"Port 3000"| JuiceShop
        Loopback -->|"Port 8081"| DVWA
    end

    subgraph External_Network["External Local Network / Wi-Fi (192.168.x.x)"]
        OtherDevice["Secondary Device (Phone / Laptop)"]
    end

    OtherDevice -.->|"BLOCKED / Refused (Not bound to 0.0.0.0)"| Loopback