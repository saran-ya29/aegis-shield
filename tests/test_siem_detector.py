"""
Aegis Shield - AS-14: Automated Regression Tests for SIEM Detection Engine
"""

import os
from src.siem_detector import SIEMDetector


def test_siem_all_planted_attacks_detected():
    """Verify that the SIEM engine identifies at least 9 planted attacks (exceeding AS-14 requirements)."""
    detector = SIEMDetector(data_dir="data")
    alerts = detector.detect_all()

    # AS-14 requires at least 9 of 12 attacks detected
    assert len(alerts) >= 9, f"Expected at least 9 attacks, got {len(alerts)}"

    attack_types = {a["attack_type"] for a in alerts}
    expected_categories = {
        "BRUTE_FORCE",
        "PASSWORD_SPRAYING",
        "IMPOSSIBLE_TRAVEL",
        "OFF_HOURS_ADMIN",
        "INSIDER_SALARY_SNOOPING",
        "MASS_EXPORT",
        "SALARY_CHANGE_NO_APPROVAL",
        "SQL_INJECTION",
        "XSS",
        "PATH_TRAVERSAL",
        "SCANNER",
        "LOGIN_BRUTE_FORCE_WEB",
    }

    # Verify coverage across attack archetypes
    assert expected_categories.issubset(attack_types), (
        f"Missing detection for: {expected_categories - attack_types}"
    )


def test_siem_critical_severity_thresholds():
    """Verify that high-impact threats are assigned CRITICAL severity."""
    detector = SIEMDetector(data_dir="data")
    alerts = detector.detect_all()

    critical_rules = {"SEC-RULE-01", "SEC-RULE-06", "SEC-RULE-07", "SEC-RULE-08"}
    critical_alerts = [a for a in alerts if a["rule_id"] in critical_rules]

    for alert in critical_alerts:
        assert alert["severity"] == "CRITICAL", (
            f"Rule {alert['rule_id']} should have CRITICAL severity."
        )


def test_impossible_travel_timing_window():
    """Verify that impossible travel detects rapid geographic transitions."""
    detector = SIEMDetector(data_dir="data")
    alerts = detector.detect_all()

    travel_alerts = [a for a in alerts if a["attack_type"] == "IMPOSSIBLE_TRAVEL"]
    assert len(travel_alerts) >= 1
    assert "hemant.mathew@znova-demo.example" in travel_alerts[0]["target"]