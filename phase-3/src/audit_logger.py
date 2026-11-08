"""
Aegis Shield - AS-13: Tamper-Evident Audit Logging Engine
Implements SHA-256 cryptographic hash-chaining for secure audit trails.
"""

import hashlib
import json
import sqlite3
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS audit_log (
    sequence_id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    actor_id TEXT NOT NULL,
    actor_role TEXT NOT NULL,
    action TEXT NOT NULL,
    resource_type TEXT NOT NULL,
    resource_id TEXT NOT NULL,
    ip_address TEXT NOT NULL,
    status TEXT NOT NULL,
    before_state TEXT,
    after_state TEXT,
    prev_hash TEXT NOT NULL,
    record_hash TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_audit_actor ON audit_log(actor_id);
CREATE INDEX IF NOT EXISTS idx_audit_action ON audit_log(action);
"""

# Genesis block seed hash for chain initialization
GENESIS_HASH = "0" * 64

# Sensitive keys that must NEVER appear in audit log payloads
REDACTED_KEYS = {"password", "secret", "token", "ssn", "aadhaar", "card_number", "cvv"}


def sanitize_payload(payload: Optional[Dict[str, Any]]) -> Optional[str]:
    """Sanitize state dictionaries to prevent logging credentials, tokens, or sensitive IDs."""
    if not payload:
        return None
    cleaned = {}
    for k, v in payload.items():
        if any(sensitive in k.lower() for sensitive in REDACTED_KEYS):
            cleaned[k] = "[REDACTED]"
        else:
            cleaned[k] = v
    return json.dumps(cleaned, sort_keys=True)


def compute_record_hash(
    seq_id: int,
    ts: str,
    actor: str,
    role: str,
    action: str,
    res_type: str,
    res_id: str,
    ip: str,
    status: str,
    before: Optional[str],
    after: Optional[str],
    prev_hash: str,
) -> str:
    """Compute deterministic SHA-256 hash over canonical representation of record fields."""
    canonical_str = (
        f"{seq_id}|{ts}|{actor}|{role}|{action}|{res_type}|"
        f"{res_id}|{ip}|{status}|{before or ''}|{after or ''}|{prev_hash}"
    )
    return hashlib.sha256(canonical_str.encode("utf-8")).hexdigest()


class AuditLogger:
    def __init__(self, db_path: str = "audit_vault.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._init_db()

    def _init_db(self):
        with self.conn:
            self.conn.executescript(SCHEMA_SQL)

    def get_latest_record(self) -> Optional[Tuple]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT sequence_id, record_hash FROM audit_log ORDER BY sequence_id DESC LIMIT 1")
        return cursor.fetchone()

    def log_event(
        self,
        actor_id: str,
        actor_role: str,
        action: str,
        resource_type: str,
        resource_id: str,
        ip_address: str,
        status: str = "SUCCESS",
        before_state: Optional[Dict[str, Any]] = None,
        after_state: Optional[Dict[str, Any]] = None,
    ) -> int:
        """Append a new tamper-evident event linked to the cryptographic chain."""
        sanitized_before = sanitize_payload(before_state)
        sanitized_after = sanitize_payload(after_state)
        now_utc = datetime.now(timezone.utc).isoformat()

        with self.conn:
            cursor = self.conn.cursor()
            last_record = self.get_latest_record()
            
            if last_record is None:
                next_seq = 1
                prev_hash = GENESIS_HASH
            else:
                next_seq = last_record[0] + 1
                prev_hash = last_record[1]

            record_hash = compute_record_hash(
                seq_id=next_seq,
                ts=now_utc,
                actor=actor_id,
                role=actor_role,
                action=action,
                res_type=resource_type,
                res_id=resource_id,
                ip=ip_address,
                status=status,
                before=sanitized_before,
                after=sanitized_after,
                prev_hash=prev_hash,
            )

            cursor.execute(
                """
                INSERT INTO audit_log (
                    sequence_id, timestamp, actor_id, actor_role, action,
                    resource_type, resource_id, ip_address, status,
                    before_state, after_state, prev_hash, record_hash
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    next_seq,
                    now_utc,
                    actor_id,
                    actor_role,
                    action,
                    resource_type,
                    resource_id,
                    ip_address,
                    status,
                    sanitized_before,
                    sanitized_after,
                    prev_hash,
                    record_hash,
                ),
            )
            return next_seq

    def verify_integrity(self) -> Tuple[bool, str, Optional[int]]:
        """
        Traverse the entire audit trail and verify cryptographic chaining.
        Returns: (is_valid, message, compromised_sequence_id)
        """
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM audit_log ORDER BY sequence_id ASC")
        rows = cursor.fetchall()

        if not rows:
            return True, "Audit log is empty.", None

        expected_prev_hash = GENESIS_HASH

        for row in rows:
            (
                seq_id,
                ts,
                actor,
                role,
                action,
                res_type,
                res_id,
                ip,
                status,
                before,
                after,
                prev_hash,
                recorded_hash,
            ) = row

            # 1. Verify backward link
            if prev_hash != expected_prev_hash:
                return (
                    False,
                    f"Broken hash chain at Sequence #{seq_id}: Expected prev_hash {expected_prev_hash[:12]}..., got {prev_hash[:12]}...",
                    seq_id,
                )

            # 2. Recalculate and verify record hash
            recomputed = compute_record_hash(
                seq_id=seq_id,
                ts=ts,
                actor=actor,
                role=role,
                action=action,
                res_type=res_type,
                res_id=res_id,
                ip=ip,
                status=status,
                before=before,
                after=after,
                prev_hash=prev_hash,
            )

            if recomputed != recorded_hash:
                return (
                    False,
                    f"Data tampering detected at Sequence #{seq_id}: Payload altered. Recomputed {recomputed[:12]}... does not match recorded {recorded_hash[:12]}...",
                    seq_id,
                )

            expected_prev_hash = recorded_hash

        return True, f"Chain intact. All {len(rows)} records verified cryptographically.", None

    def simulate_tampering(self, sequence_id: int, new_after_state: str):
        """Simulate an insider or adversary modifying a historic database row directly."""
        with self.conn:
            self.conn.execute(
                "UPDATE audit_log SET after_state = ? WHERE sequence_id = ?",
                (new_after_state, sequence_id),
            )

    def close(self):
        """Close the database connection handle."""
        self.conn.close()