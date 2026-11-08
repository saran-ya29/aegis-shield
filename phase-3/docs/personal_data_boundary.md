# Personal Data Boundary Analysis: Aura Workforce

## 1. Is a Name by Itself Personal Data?
Under modern data protection frameworks (such as GDPR Art. 4(1) and the Indian DPDP Act 2023), personal data is defined as any information relating to an identified or identifiable natural person.
* In complete isolation without any context, a common name (e.g., "Ganesh Murthy") in the public domain may not uniquely pinpoint one specific individual.
* However, inside an enterprise system (Aura Workforce), a name is **never in isolation**. It indexes a specific employee identifier (`EMP-XXXX`), making it personal data (PII).

## 2. A Name Plus Department
When combined with organizational context such as `department_id` (e.g., "Ganesh Murthy in D01 Executive / Legal"), the anonymity set shrinks completely. This combination enables immediate and unambiguous identification of the exact individual.

## 3. Where the Boundary Is Drawn
The definitive boundary is **identifiability and linkability**:
* Any data point that uniquely identifies a living individual, or can be combined with other reasonably accessible datasets to do so, constitutes **Personal Data**.
* Data that reveals financial status (`net_pay`, `tds`), medical history (`leave_requests.reason`), or lifestyle patterns (`commute_distance_km`, `career_gap_months`) attached to an identifier crosses into **Restricted / Sensitive Personal Data**.
