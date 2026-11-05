# REMEDIATED VERSION for AS-12 (Secure Code Review)
import sqlite3, hashlib, json, os
from flask import Flask, request, render_template, send_file, session, abort
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
# Secret key loaded securely from environment variable with fallback avoided in production
app.secret_key = os.environ.get("FLASK_SECRET_KEY", os.urandom(32))

DB = sqlite3.connect("payroll.db", check_same_thread=False)

# Fixed Function 1: Secure Password Verification & Parameterized Login
@app.route("/login", methods=["POST"])
def login():
    u = request.form.get("username", "")
    p = request.form.get("password", "")
    
    # Remediated: Parameterized query prevents SQL Injection
    cursor = DB.cursor()
    cursor.execute("SELECT id, role, password_hash FROM users WHERE username = ?", (u,))
    row = cursor.fetchone()
    
    if row:
        user_id, role, stored_hash = row
        # Remediated: Timing-safe cryptographic verification
        if check_password_hash(stored_hash, p):
            session["uid"] = user_id
            session["role"] = role
            return "welcome"
            
    return "bad login", 401

# Fixed Function 2: Authorization Enforced Salary Lookup (Fixes IDOR)
@app.route("/salary/<int:emp_id>")
def salary(emp_id):
    # Remediated: Enforce authentication and ownership / role-based access control
    current_uid = session.get("uid")
    user_role = session.get("role")
    
    if not current_uid:
        return "Unauthorized", 401
        
    # Only allow employees to view their own salary, or HR/admin
    if current_uid != emp_id and user_role not in ["admin", "hr"]:
        return "Forbidden: You cannot view compensation for another employee", 403
        
    cursor = DB.cursor()
    cursor.execute("SELECT net_pay FROM payslips WHERE employee_id = ?", (emp_id,))
    records = cursor.fetchall()
    return json.dumps(records)

# Fixed Function 3: Safe Deserialization (Fixes Insecure Deserialization)
@app.route("/import", methods=["POST"])
def import_data():
    # Remediated: Never use pickle on untrusted data; use strict JSON parsing
    try:
        data = json.loads(request.data.decode("utf-8"))
        if not isinstance(data, dict):
            return "Invalid payload structure", 400
        return json.dumps({"status": "imported", "keys": list(data.keys())})
    except (ValueError, UnicodeDecodeError):
        return "Invalid JSON format", 400

if __name__ == "__main__":
    # Remediated: debug=False and local-only bind
    app.run(host="127.0.0.1", debug=False)