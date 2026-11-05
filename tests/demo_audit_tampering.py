"""
Aegis Shield - AS-13: Audit Logging Demonstration & Tamper Detection
Proves cryptographic hash chain verification and insider threat detection.
"""

import os
import sys

# Ensure src module is discoverable
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.audit_logger import AuditLogger

DEMO_DB = "evidence/demo_audit_vault.db"


def run_demo():
    print("=" * 70)
    print("AEGIS SHIELD: AS-13 AUDIT LOGGING & TAMPER DETECTION DEMO")
    print("=" * 70)

    # Clean previous demo run if present
    if os.path.exists(DEMO_DB):
        os.remove(DEMO_DB)

    logger = AuditLogger(db_path=DEMO_DB)

    print("\n[*] Phase 1: Recording Audit Trail Events...")
    # Event 1: Normal employee login
    seq1 = logger.log_event(
        actor_id="EMP-1042",
        actor_role="EMPLOYEE",
        action="AUTH_LOGIN",
        resource_type="SESSION",
        resource_id="SES-9011",
        ip_address="192.168.10.45",
        status="SUCCESS",
        after_state={"auth_method": "PASSWORD_MFA"},
    )
    print(f"  [+] Logged Event #{seq1}: EMP-1042 logged in.")

    # Event 2: Legitimate salary query
    seq2 = logger.log_event(
        actor_id="EMP-1042",
        actor_role="EMPLOYEE",
        action="VIEW_SALARY",
        resource_type="PAYSLIP",
        resource_id="PAY-2026-10",
        ip_address="192.168.10.45",
        status="SUCCESS",
        after_state={"viewed_employee_id": 1042, "net_pay": 4500.00},
    )
    print(f"  [+] Logged Event #{seq2}: EMP-1042 viewed personal salary slip.")

    # Event 3: Insider threat scenario - Rogue HR modifies salary
    seq3 = logger.log_event(
        actor_id="HR-ADM-009",
        actor_role="PAYROLL_ADMIN",
        action="UPDATE_SALARY",
        resource_type="SALARY_RECORD",
        resource_id="EMP-1042",
        ip_address="10.0.4.12",
        status="SUCCESS",
        before_state={"net_pay": 4500.00, "grade": "L3"},
        after_state={"net_pay": 12500.00, "grade": "L5", "memo": "Unapproved off-cycle adjustment"},
    )
    print(f"  [!] Logged Event #{seq3}: HR-ADM-009 modified salary for EMP-1042 from 4500.00 to 12500.00.")

    # Event 4: Routine report export
    seq4 = logger.log_event(
        actor_id="HR-MGR-002",
        actor_role="HR_MANAGER",
        action="EXPORT_PAYROLL_RUN",
        resource_type="REPORT",
        resource_id="RUN-2026-W44",
        ip_address="10.0.4.20",
        status="SUCCESS",
        after_state={"total_records": 150},
    )
    print(f"  [+] Logged Event #{seq4}: HR-MGR-002 exported payroll run report.")

    print("\n[*] Phase 2: Verifying Cryptographic Chain Integrity (Untampered)...")
    valid, message, comp_id = logger.verify_integrity()
    print(f"  Chain Status: {'VALID [PASS]' if valid else 'INVALID [FAIL]'}")
    print(f"  Result: {message}")
    assert valid is True, "Pristine chain must verify successfully!"

    print("\n[*] Phase 3: Simulating Adversary / Insider Tampering...")
    print(f"  [!] Rogue actor HR-ADM-009 attempts to alter historical Event #{seq3} to hide unauthorized raise...")
    logger.simulate_tampering(
        sequence_id=seq3,
        new_after_state='{"grade": "L3", "memo": "Standard annual COLA adjustment", "net_pay": 4700.00}',
    )
    print(f"  [!] Record #{seq3} directly altered in database without updating cryptographic hash.")

    print("\n[*] Phase 4: Re-Verifying Chain Integrity (Post-Tampering)...")
    valid_post, message_post, comp_id_post = logger.verify_integrity()
    print(f"  Chain Status: {'VALID [UNEXPECTED]' if valid_post else 'TAMPERING DETECTED [SUCCESS]'}")
    print(f"  Security Alert: {message_post}")
    print(f"  Compromised Sequence ID: #{comp_id_post}")

    assert valid_post is False, "Tampered chain must fail integrity check!"
    assert comp_id_post == seq3, f"Tamper detector must pinpoint Sequence #{seq3}!"
    print("\n[+] Verification Complete: Tamper-evident logging successfully proved.")


if __name__ == "__main__":
    run_demo()