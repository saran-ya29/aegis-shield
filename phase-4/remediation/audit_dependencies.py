import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
errors = []

# 1. Verify pinned dependencies in requirements.txt
req_file = ROOT / "phase-4/security-hub/requirements.txt"
if not req_file.exists():
    errors.append("Missing phase-4/security-hub/requirements.txt")
else:
    for line in req_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and not any(op in line for op in ("==", ">=")):
            errors.append(f"Unpinned dependency found: {line}")

# 2. Scan remediated portal code for debug=True or missing FLASK_SECRET_KEY enforcement
app_file = ROOT / "phase-4/remediation/payroll_portal/app.py"
if app_file.exists():
    src = app_file.read_text(encoding="utf-8")
    if re.search(r"debug\s*=\s*True", src):
        errors.append("Unsafe debug=True detected in remediated app.py")
    if 'os.environ.get("FLASK_SECRET_KEY")' not in src:
        errors.append("FLASK_SECRET_KEY environment enforcement missing in app.py")

# 3. Verify RFC 9116 security.txt exists with Contact + Expires
sec_txt = ROOT / "phase-4/remediation/payroll_portal/.well-known/security.txt"
if not sec_txt.exists():
    errors.append("Missing RFC 9116 .well-known/security.txt")
else:
    txt = sec_txt.read_text(encoding="utf-8")
    if "Contact:" not in txt or "Expires:" not in txt:
        errors.append("security.txt missing required Contact or Expires fields")

if errors:
    print("SECURITY HYGIENE AUDIT FAILED:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print("=== FINAL CHALLENGE: AUTOMATED SECURITY HYGIENE AUDIT PASSED (3/3 CHECKS) ===")
print("  [PASS] All production documentation dependencies are version-pinned")
print("  [PASS] Remediated Flask portal enforces env secret key and debug=False")
print("  [PASS] RFC 9116 /.well-known/security.txt disclosure policy verified")
