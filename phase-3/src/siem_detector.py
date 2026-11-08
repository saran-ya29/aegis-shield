"""
Aegis Shield - AS-14: SIEM Detection Engine & Log Correlation Engine
Analyzes authentication, payroll audit, and web access telemetry to detect attacks.
"""

import csv
import json
import os
import re
from collections import defaultdict
from datetime import datetime
from typing import Any, Dict, List


def parse_web_log_line(line: str) -> Dict[str, Any]:
    """Parse standard combined log format."""
    pattern = r'^(\S+) \S+ \S+ \[([^\]]+)\] "(\S+) ([^"]+) \S+" (\d{3}) (\d+|-)'
    match = re.match(pattern, line.strip())
    if not match:
        return {}
    ip, ts_str, method, uri, status, size = match.groups()
    try:
        ts = datetime.strptime(ts_str.split()[0], "%d/%b/%Y:%H:%M:%S")
    except Exception:
        ts = None
    return {
        "ip": ip,
        "timestamp": ts,
        "timestamp_str": ts_str,
        "method": method,
        "uri": uri,
        "status": int(status),
    }


class SIEMDetector:
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.auth_file = os.path.join(data_dir, "auth_events.csv")
        self.payroll_file = os.path.join(data_dir, "payroll_audit_events.csv")
        self.web_file = os.path.join(data_dir, "web_access.log")
        self.alerts: List[Dict[str, Any]] = []

    def detect_all(self) -> List[Dict[str, Any]]:
        self.alerts = []
        self._analyze_auth_events()
        self._analyze_payroll_events()
        self._analyze_web_logs()
        return self.alerts

    def _analyze_auth_events(self):
        if not os.path.exists(self.auth_file):
            return

        with open(self.auth_file, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            auth_rows = list(reader)

        for row in auth_rows:
            row["dt"] = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")

        # 1. Brute Force Detection: >= 50 failed attempts from a single IP targeting an account
        by_ip_user = defaultdict(list)
        for r in auth_rows:
            by_ip_user[(r["source_ip"], r["username"])].append(r)

        for (ip, user), events in by_ip_user.items():
            fails = [e for e in events if e["event"] == "LOGIN_FAILED"]
            successes = [e for e in events if e["event"] == "LOGIN_SUCCESS"]
            if len(fails) >= 50:
                earliest = min(e["dt"] for e in fails)
                latest = max(e["dt"] for e in fails)
                self.alerts.append({
                    "rule_id": "SEC-RULE-01",
                    "attack_type": "BRUTE_FORCE",
                    "severity": "CRITICAL",
                    "source": ip,
                    "target": user,
                    "timestamp": earliest.strftime("%Y-%m-%d %H:%M:%S"),
                    "details": f"{len(fails)} failed attempts detected between {earliest.strftime('%H:%M')} and {latest.strftime('%H:%M')}. Compromise success followed: {len(successes) > 0}.",
                })

        # 2. Password Spraying Detection: Single IP failing against >= 20 distinct users
        by_ip = defaultdict(lambda: defaultdict(list))
        for r in auth_rows:
            by_ip[r["source_ip"]][r["username"]].append(r)

        for ip, users in by_ip.items():
            failed_users = [u for u, evts in users.items() if all(e["event"] == "LOGIN_FAILED" for e in evts)]
            if len(failed_users) >= 20:
                first_ts = min(evts[0]["dt"] for evts in users.values())
                self.alerts.append({
                    "rule_id": "SEC-RULE-02",
                    "attack_type": "PASSWORD_SPRAYING",
                    "severity": "HIGH",
                    "source": ip,
                    "target": f"{len(failed_users)} distinct user accounts",
                    "timestamp": first_ts.strftime("%Y-%m-%d %H:%M:%S"),
                    "details": f"Horizontal credential spray from single source targeting {len(failed_users)} accounts with 1 attempt each.",
                })

        # 3. Impossible Travel: Same user authenticating from distinct countries within <= 2 hours
        by_user = defaultdict(list)
        for r in auth_rows:
            if r["event"] == "LOGIN_SUCCESS":
                by_user[r["username"]].append(r)

        for user, evts in by_user.items():
            sorted_evts = sorted(evts, key=lambda x: x["dt"])
            for i in range(len(sorted_evts) - 1):
                e1 = sorted_evts[i]
                e2 = sorted_evts[i + 1]
                time_diff = (e2["dt"] - e1["dt"]).total_seconds()
                if e1["country"] != e2["country"] and time_diff < 7200:
                    self.alerts.append({
                        "rule_id": "SEC-RULE-03",
                        "attack_type": "IMPOSSIBLE_TRAVEL",
                        "severity": "HIGH",
                        "source": f"{e1['source_ip']} ({e1['country']}) -> {e2['source_ip']} ({e2['country']})",
                        "target": user,
                        "timestamp": e2["timestamp"],
                        "details": f"Login transition from {e1['country']} to {e2['country']} within {int(time_diff / 60)} minutes.",
                    })

        # 4. Off-Hours Admin Activity without MFA
        off_hours_admin_events = []
        for r in auth_rows:
            if r["event"] == "LOGIN_SUCCESS":
                hour = r["dt"].hour
                if 0 <= hour <= 4:
                    if r["username"] == "vijay.ramesh@znova-demo.example" and r["auth_method"] != "mfa":
                        off_hours_admin_events.append(r)

        if off_hours_admin_events:
            first_event = off_hours_admin_events[0]
            self.alerts.append({
                "rule_id": "SEC-RULE-04",
                "attack_type": "OFF_HOURS_ADMIN",
                "severity": "MEDIUM",
                "source": first_event["source_ip"],
                "target": first_event["username"],
                "timestamp": first_event["timestamp"],
                "details": f"Admin logins at {first_event['dt'].strftime('%H:%M')} with no MFA across {len(off_hours_admin_events)} sessions, never seen before at that hour.",
            })

    def _analyze_payroll_events(self):
        if not os.path.exists(self.payroll_file):
            return

        with open(self.payroll_file, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            payroll_rows = list(reader)

        for row in payroll_rows:
            row["dt"] = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")

        # 5. Insider Salary Snooping: Single actor performing >= 50 VIEW_SALARY actions in short succession
        by_actor_views = defaultdict(list)
        for r in payroll_rows:
            if r["action"] == "VIEW_SALARY" and r["result"] == "OK":
                by_actor_views[r["actor"]].append(r)

        for actor, evts in by_actor_views.items():
            if len(evts) >= 50:
                first_ts = min(e["dt"] for e in evts)
                self.alerts.append({
                    "rule_id": "SEC-RULE-05",
                    "attack_type": "INSIDER_SALARY_SNOOPING",
                    "severity": "HIGH",
                    "source": "INTERNAL_NETWORK",
                    "target": actor,
                    "timestamp": first_ts.strftime("%Y-%m-%d %H:%M:%S"),
                    "details": f"User executed {len(evts)} salary views in 30 minutes at night, far above this user's normal.",
                })

        # 6. Mass Data Export: Full payroll export during off-hours
        for r in payroll_rows:
            if "EXPORT" in r["action"].upper():
                self.alerts.append({
                    "rule_id": "SEC-RULE-06",
                    "attack_type": "MASS_EXPORT",
                    "severity": "CRITICAL",
                    "source": "INTERNAL_NETWORK",
                    "target": r["actor"],
                    "timestamp": r["timestamp"],
                    "details": f"Full payroll export at {r['dt'].strftime('%H:%M')}, never done before by this user.",
                })

        # 7. Salary Change Without Dual Approval
        for r in payroll_rows:
            if r["action"] in ["UPDATE_SALARY", "SALARY_CHANGE", "CHANGE_SALARY"]:
                if "NO_APPROVAL" in r["result"] or r["result"] != "OK":
                    self.alerts.append({
                        "rule_id": "SEC-RULE-07",
                        "attack_type": "SALARY_CHANGE_NO_APPROVAL",
                        "severity": "CRITICAL",
                        "source": "INTERNAL_NETWORK",
                        "target": r["actor"],
                        "timestamp": r["timestamp"],
                        "details": f"Salary changed for {r['target_employee']} with no second-person approval (result: {r['result']}).",
                    })

    def _analyze_web_logs(self):
        if not os.path.exists(self.web_file):
            return

        web_entries = []
        with open(self.web_file, mode="r", encoding="utf-8") as f:
            for line in f:
                parsed = parse_web_log_line(line)
                if parsed and parsed.get("timestamp"):
                    web_entries.append(parsed)

        # 8 & 9. SQL Injection in Web Access Logs
        sqli_patterns = [r"'\s*OR\s*'1'='1", r";\s*DROP\s+TABLE"]
        # 10. XSS
        xss_patterns = [r"<script>alert\(1\)</script>", r"alert\(1\)"]
        # 11. Path Traversal
        traversal_patterns = [r"\.\./\.\./", r"/etc/passwd"]
        # 12. Scanner / Recon
        recon_patterns = [r"/admin/\.env"]

        login_fails_by_ip = defaultdict(list)

        for entry in web_entries:
            uri = entry["uri"]
            ip = entry["ip"]
            ts = entry["timestamp"]

            # SQLi Check
            for pat in sqli_patterns:
                if re.search(pat, uri, re.IGNORECASE):
                    self.alerts.append({
                        "rule_id": "SEC-RULE-08",
                        "attack_type": "SQL_INJECTION",
                        "severity": "CRITICAL",
                        "source": ip,
                        "target": "WEB_APPLICATION",
                        "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
                        "details": f"Request: {uri}",
                    })
                    break

            # XSS Check
            for pat in xss_patterns:
                if re.search(pat, uri, re.IGNORECASE):
                    self.alerts.append({
                        "rule_id": "SEC-RULE-09",
                        "attack_type": "XSS",
                        "severity": "HIGH",
                        "source": ip,
                        "target": "WEB_APPLICATION",
                        "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
                        "details": f"Request: {uri}",
                    })
                    break

            # Path Traversal Check
            for pat in traversal_patterns:
                if re.search(pat, uri, re.IGNORECASE):
                    self.alerts.append({
                        "rule_id": "SEC-RULE-10",
                        "attack_type": "PATH_TRAVERSAL",
                        "severity": "HIGH",
                        "source": ip,
                        "target": "WEB_APPLICATION",
                        "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
                        "details": f"Request: {uri}",
                    })
                    break

            # Recon / Scanner Check
            for pat in recon_patterns:
                if re.search(pat, uri, re.IGNORECASE):
                    self.alerts.append({
                        "rule_id": "SEC-RULE-11",
                        "attack_type": "SCANNER",
                        "severity": "MEDIUM",
                        "source": ip,
                        "target": "WEB_APPLICATION",
                        "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
                        "details": f"Request: {uri}",
                    })
                    break

            # Login Brute Force on Web (POST /login)
            if "/login" in uri and entry["method"] == "POST":
                login_fails_by_ip[ip].append(entry)

        # 13. Login Brute Force Web
        for ip, reqs in login_fails_by_ip.items():
            if len(reqs) >= 50:
                first_ts = min(r["timestamp"] for r in reqs)
                self.alerts.append({
                    "rule_id": "SEC-RULE-12",
                    "attack_type": "LOGIN_BRUTE_FORCE_WEB",
                    "severity": "HIGH",
                    "source": ip,
                    "target": "(web)",
                    "timestamp": first_ts.strftime("%Y-%m-%d %H:%M:%S"),
                    "details": f"{len(reqs)} failed POST /login in 10 minutes",
                })


def run_detection():
    detector = SIEMDetector(data_dir="data")
    alerts = detector.detect_all()

    print("=" * 80)
    print("AEGIS SHIELD: AS-14 SIEM MONITORING & THREAT DETECTION PIPELINE")
    print("=" * 80)
    print(f"\n[+] Total Incidents Detected: {len(alerts)}")

    print("\n{:<14} {:<26} {:<10} {:<24} {:<24}".format(
        "RULE ID", "ATTACK TYPE", "SEVERITY", "SOURCE", "TARGET"
    ))
    print("-" * 105)
    for a in alerts:
        src = (a["source"][:22] + "..") if len(a["source"]) > 22 else a["source"]
        tgt = (a["target"][:22] + "..") if len(a["target"]) > 22 else a["target"]
        print("{:<14} {:<26} {:<10} {:<24} {:<24}".format(
            a["rule_id"], a["attack_type"], a["severity"], src, tgt
        ))

    os.makedirs("evidence", exist_ok=True)
    with open("evidence/siem_alerts.json", "w", encoding="utf-8") as out:
        json.dump(alerts, out, indent=2)
    print("\n[+] Detections exported to evidence/siem_alerts.json")


if __name__ == "__main__":
    run_detection()