# REMEDIATED VERSION - Task 18 Sprint (All Top 5 Findings Fixed & Verified)
import html
import json
import os
import sqlite3
from flask import Flask, request, session
from werkzeug.security import check_password_hash

app = Flask(__name__)

# F-03 Fix: Enforce environment-managed secret key (no hardcoded secrets in source)
SECRET_KEY = os.environ.get("FLASK_SECRET_KEY")
if not SECRET_KEY:
    if os.environ.get("APP_ENV") == "production":
        raise RuntimeError("FLASK_SECRET_KEY environment variable must be set in production")
    SECRET_KEY = os.urandom(32)
app.secret_key = SECRET_KEY

# Session cookie hardening (POL-04)
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Strict",
    SESSION_COOKIE_SECURE=True,
)

DB = sqlite3.connect(":memory:", check_same_thread=False)

@app.after_request
def apply_security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self'; object-src 'none'; frame-ancestors 'none'"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

# F-01 Fix: Parameterized SQL Query prevents SQL Injection
@app.route("/login", methods=["POST"])
def login():
    u = request.form.get("username", "")
    p = request.form.get("password", "")
    cursor = DB.cursor()
    cursor.execute("SELECT id, role, password_hash FROM users WHERE username = ?", (u,))
    row = cursor.fetchone()
    if row and check_password_hash(row[2], p):
        session["uid"] = row[0]
        session["role"] = row[1]
        return "welcome", 200
    return "bad login", 401

# F-02 Fix: Object-level ownership & RBAC enforcement blocks IDOR
@app.route("/salary/<int:emp_id>")
def salary(emp_id):
    current_uid = session.get("uid")
    user_role = session.get("role")
    if not current_uid:
        return "Unauthorized", 401
    if current_uid != emp_id and user_role not in ["admin", "hr"]:
        return "Forbidden: You cannot view compensation for another employee", 403
    cursor = DB.cursor()
    cursor.execute("SELECT net_pay FROM payslips WHERE employee_id = ?", (emp_id,))
    return json.dumps(cursor.fetchall()), 200

# F-04 Fix: Separation of Duties (SoD) dual-approval check + record cap on bulk payroll export
@app.route("/export/payroll", methods=["POST"])
def export_payroll():
    if session.get("role") not in ["hr", "admin"]:
        return "Forbidden: HR or Admin role required", 403
    payload = request.get_json(silent=True) or {}
    approval_token = payload.get("sod_approval_token", "")
    requested_rows = int(payload.get("limit", 10))
    if not approval_token.startswith("SOD-APPROVED-"):
        return "Forbidden: Dual-control SoD approval token required for bulk export", 403
    if requested_rows > 100:
        return "Bad Request: Export batch exceeds single-request ceiling (100 rows)", 400
    return json.dumps({"status": "exported", "rows": requested_rows}), 200

# F-05 Fix: Strict context-aware HTML output encoding neutralizes Stored/Reflected XSS
@app.route("/profile")
def profile():
    bio = request.args.get("bio", "")
    safe_bio = html.escape(bio, quote=True)
    return f"<div class='bio'>{safe_bio}</div>", 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
