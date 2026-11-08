import csv
import os
import pytest

MATRIX_PATH = os.path.join(os.path.dirname(__file__), "..", "docs", "rbac_matrix.csv")

@pytest.fixture(scope="module")
def rbac_matrix():
    assert os.path.exists(MATRIX_PATH), f"Matrix not found at {MATRIX_PATH}"
    matrix = {}
    with open(MATRIX_PATH, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            matrix[row["resource_action"]] = row
    return matrix

# 1. Least Privilege: Employee cannot view general organization payslips
def test_employee_cannot_view_all_payslips(rbac_matrix):
    assert rbac_matrix["view_payslip_compensation"]["EMPLOYEE"] == "Own only"

# 2. Least Privilege: Employee cannot initiate payroll runs
def test_employee_cannot_create_payroll(rbac_matrix):
    assert rbac_matrix["create_payroll_batch"]["EMPLOYEE"] == "No"

# 3. Separation of Duties: HR drafts payroll but CANNOT approve it
def test_sod_hr_cannot_approve_payroll(rbac_matrix):
    assert rbac_matrix["create_payroll_batch"]["HR"] == "Yes"
    assert rbac_matrix["approve_payroll_batch"]["HR"] == "No"

# 4. Separation of Duties: Admin approves payroll but CANNOT create it
def test_sod_admin_cannot_create_payroll(rbac_matrix):
    assert rbac_matrix["approve_payroll_batch"]["ADMIN"] == "Yes"
    assert rbac_matrix["create_payroll_batch"]["ADMIN"] == "No"

# 5. Log Integrity: WORM principle - No role can delete audit logs
def test_immutable_audit_logs(rbac_matrix):
    for role in ["ADMIN", "HR", "MANAGER", "EMPLOYEE"]:
        assert rbac_matrix["delete_audit_logs"][role] == "No"

# 6. Least Privilege: Non-admin roles cannot access terminal/SSH
def test_ssh_restricted_to_admin(rbac_matrix):
    assert rbac_matrix["access_terminal_ssh"]["ADMIN"] == "Yes"
    for role in ["HR", "MANAGER", "EMPLOYEE"]:
        assert rbac_matrix["access_terminal_ssh"][role] == "No"

# 7. Data Privacy: Employee profiles are strictly Own only for non-HR
def test_profile_view_privilege(rbac_matrix):
    assert rbac_matrix["view_employee_profile"]["HR"] == "Yes"
    assert rbac_matrix["view_employee_profile"]["MANAGER"] == "Own only"
    assert rbac_matrix["view_employee_profile"]["EMPLOYEE"] == "Own only"

# 8. Operational Boundaries: Only managers can approve team leave
def test_leave_approval_restricted_to_manager(rbac_matrix):
    assert rbac_matrix["approve_leave"]["MANAGER"] == "Yes"
    assert rbac_matrix["approve_leave"]["EMPLOYEE"] == "No"

# 9. Financial Protection: General ledger mutations barred from human roles
def test_ledger_modification_prohibited(rbac_matrix):
    for role in ["ADMIN", "HR", "MANAGER", "EMPLOYEE"]:
        assert rbac_matrix["post_ledger_entries"][role] == "No"

# 10. Privilege Escalation Defense: Role assignment restricted to Admin
def test_role_assignment_restricted(rbac_matrix):
    assert rbac_matrix["assign_security_roles"]["ADMIN"] == "Yes"
    for role in ["HR", "MANAGER", "EMPLOYEE"]:
        assert rbac_matrix["assign_security_roles"][role] == "No"