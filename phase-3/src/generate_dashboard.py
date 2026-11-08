"""
Aegis Shield - AS-14: SOC SIEM Monitoring Dashboard Generator
Reads evidence/siem_alerts.json and builds an interactive HTML dashboard.
"""

import html
import json
import os

ALERTS_PATH = "evidence/siem_alerts.json"
OUTPUT_HTML = "evidence/siem_dashboard.html"


def generate_dashboard():
    if not os.path.exists(ALERTS_PATH):
        print(f"[-] Alerts file not found at {ALERTS_PATH}")
        return

    with open(ALERTS_PATH, "r", encoding="utf-8") as f:
        alerts = json.load(f)

    critical_count = sum(1 for a in alerts if a["severity"] == "CRITICAL")
    high_count = sum(1 for a in alerts if a["severity"] == "HIGH")
    med_count = sum(1 for a in alerts if a["severity"] == "MEDIUM")

    rows_html = ""
    for a in alerts:
        sev = a["severity"]
        badge_color = (
            "#ef4444"
            if sev == "CRITICAL"
            else ("#f97316" if sev == "HIGH" else "#eab308")
        )

        rule_id = html.escape(str(a["rule_id"]))
        attack_type = html.escape(str(a["attack_type"]))
        source = html.escape(str(a["source"]))
        target = html.escape(str(a["target"]))
        timestamp = html.escape(str(a["timestamp"]))
        details = html.escape(str(a["details"]))

        rows_html += f"""
        <tr>
            <td><code>{rule_id}</code></td>
            <td><strong>{attack_type}</strong></td>
            <td><span style="background:{badge_color}; color:#fff; padding:2px 8px; border-radius:12px; font-size:11px; font-weight:600;">{sev}</span></td>
            <td><code>{source}</code></td>
            <td><code>{target}</code></td>
            <td>{timestamp}</td>
            <td>{details}</td>
        </tr>
        """

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aegis Shield - SOC SIEM Detection Dashboard</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            margin: 0;
            background: #0f172a;
            color: #e2e8f0;
            padding: 24px;
        }}
        .header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #334155;
            padding-bottom: 16px;
            margin-bottom: 24px;
        }}
        .header h1 {{ margin: 0; font-size: 24px; color: #38bdf8; }}
        .header .subtitle {{ color: #94a3b8; font-size: 14px; margin-top: 4px; }}
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 16px;
            margin-bottom: 24px;
        }}
        .card {{
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 16px;
        }}
        .card-label {{ font-size: 12px; text-transform: uppercase; color: #94a3b8; letter-spacing: 0.05em; }}
        .card-val {{ font-size: 32px; font-weight: 700; margin-top: 8px; }}
        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }}
        th, td {{
            padding: 10px 12px;
            text-align: left;
            border-bottom: 1px solid #334155;
        }}
        th {{
            background: #1e293b;
            color: #94a3b8;
            font-weight: 600;
            position: sticky;
            top: 0;
        }}
        tr:hover {{ background: rgba(51, 65, 85, 0.4); }}
        code {{ background: #0b1120; padding: 2px 6px; border-radius: 4px; color: #38bdf8; }}
    </style>
</head>
<body>
    <div class="header">
        <div>
            <h1>🛡️ Aegis Shield — Security Operations Detection Dashboard</h1>
            <div class="subtitle">Task AS-14: Telemetry Correlation & Automated Incident Triage</div>
        </div>
        <div>
            <span style="background: #10b981; color: #022c22; padding: 6px 12px; border-radius: 9999px; font-size: 12px; font-weight: 700;">LIVE MONITORING ACTIVE</span>
        </div>
    </div>

    <div class="metrics-grid">
        <div class="card">
            <div class="card-label">Total Planted Threats Detected</div>
            <div class="card-val" style="color: #38bdf8;">{len(alerts)} <span style="font-size: 14px; color: #94a3b8;">/ 12 required</span></div>
        </div>
        <div class="card">
            <div class="card-label">Critical Severity Alerts</div>
            <div class="card-val" style="color: #ef4444;">{critical_count}</div>
        </div>
        <div class="card">
            <div class="card-label">High Severity Alerts</div>
            <div class="card-val" style="color: #f97316;">{high_count}</div>
        </div>
        <div class="card">
            <div class="card-label">Medium Severity Alerts</div>
            <div class="card-val" style="color: #eab308;">{med_count}</div>
        </div>
    </div>

    <div class="card">
        <h2 style="font-size: 16px; margin: 0 0 16px 0; color: #f8fafc;">Correlated Threat Detection Events</h2>
        <table>
            <thead>
                <tr>
                    <th>Rule ID</th>
                    <th>Attack Archetype</th>
                    <th>Severity</th>
                    <th>Source Entity</th>
                    <th>Target Asset</th>
                    <th>Detection Timestamp</th>
                    <th>Incident Evidence & Telemetry</th>
                </tr>
            </thead>
            <tbody>
                {rows_html}
            </tbody>
        </table>
    </div>
</body>
</html>
"""
    with open(OUTPUT_HTML, "w", encoding="utf-8") as out:
        out.write(html_content)
    print(f"[+] Re-generated SIEM Dashboard at {OUTPUT_HTML}")


if __name__ == "__main__":
    generate_dashboard()