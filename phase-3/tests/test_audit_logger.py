"""
Aegis Shield - AS-13: Automated Regression Tests for Tamper-Evident Audit Logging
"""

import os
import pytest
from src.audit_logger import AuditLogger, compute_record_hash, sanitize_payload

TEST_DB = "evidence/test_audit_temp.db"


@pytest.fixture
def logger():
    if os.path.exists(TEST_DB):
        try:
            os.remove(TEST_DB)
        except OSError:
            pass

    log_instance = AuditLogger(db_path=TEST_DB)
    yield log_instance

    # Release SQLite file handle before file cleanup on Windows
    log_instance.close()
    if os.path.exists(TEST_DB):
        try:
            os.remove(TEST_DB)
        except OSError:
            pass


def test_audit_event_logging(logger):
    """Verify standard event logging and sequence numbering."""
    seq1 = logger.log_event(
        actor_id="EMP-100",
        actor_role="EMPLOYEE",
        action="LOGIN",
        resource_type="SESSION",
        resource_id="SES-01",
        ip_address="127.0.0.1",
    )
    seq2 = logger.log_event(
        actor_id="EMP-100",
        actor_role="EMPLOYEE",
        action="VIEW_SALARY",
        resource_type="PAYSLIP",
        resource_id="PAY-01",
        ip_address="127.0.0.1",
    )
    assert seq1 == 1
    assert seq2 == 2

    valid, msg, comp_id = logger.verify_integrity()
    assert valid is True
    assert comp_id is None


def test_sensitive_data_sanitization():
    """Verify that credentials, tokens, and prohibited IDs are redacted prior to hashing/storage."""
    raw = {
        "username": "alice",
        "password": "CleartextPassword123!",
        "token": "bearer-eyJhbGciOi...",
        "salary": 5000,
        "card_number": "4111222233334444",
    }
    sanitized = sanitize_payload(raw)
    assert "CleartextPassword123!" not in sanitized
    assert "bearer-eyJhbGciOi..." not in sanitized
    assert "4111222233334444" not in sanitized
    assert "[REDACTED]" in sanitized


def test_tamper_detection_on_modified_row(logger):
    """Verify that modifying historic data breaks cryptographic verification."""
    logger.log_event("HR-01", "ADMIN", "CREATE_PAYROLL", "PAYROLL", "PR-01", "10.0.0.1")
    seq_target = logger.log_event(
        actor_id="HR-01",
        actor_role="ADMIN",
        action="UPDATE_SALARY",
        resource_type="SALARY",
        resource_id="EMP-500",
        ip_address="10.0.0.1",
        before_state={"salary": 4000},
        after_state={"salary": 9000},
    )
    logger.log_event("HR-02", "ADMIN", "APPROVE_RUN", "PAYROLL", "PR-01", "10.0.0.2")

    # Verify intact
    valid, _, _ = logger.verify_integrity()
    assert valid is True

    # Tamper with row
    logger.simulate_tampering(seq_target, '{"salary": 4200}')

    # Verify detection
    valid_after, msg, comp_seq = logger.verify_integrity()
    assert valid_after is False
    assert comp_seq == seq_target
    assert "Data tampering detected" in msg