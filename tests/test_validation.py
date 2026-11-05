"""
tests/test_validation.py
Defensive tests asserting parameterized querying, output encoding,
and object-level access control boundaries.
"""

import pytest
import re

# 1. SQL Injection Defense Test
def execute_parameterized_lookup(email_param: str, password_param: str, mock_db: list) -> dict:
    for user in mock_db:
        if user["email"] == email_param and user["password"] == password_param:
            return user
    return None

def test_sqli_characters_do_not_bypass_authentication():
    mock_users = [
        {"id": 1, "email": "admin@juice-sh.op", "password": "SuperSecretPassword123", "role": "admin"},
        {"id": 2, "email": "employee@juice-sh.op", "password": "UserPassword456", "role": "employee"}
    ]
    malicious_email = "admin@juice-sh.op'--"
    result = execute_parameterized_lookup(malicious_email, "anyPassword", mock_users)
    assert result is None, "SQL Injection payload must not authenticate"


# 2. XSS Output Encoding Test
def sanitize_dom_output(raw_input: str) -> str:
    entity_map = {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#x27;"}
    return re.sub(r"[&<>\"']", lambda match: entity_map[match.group(0)], raw_input)

def test_script_tags_are_contextually_encoded():
    xss_payload = '<iframe src="javascript:alert(`XSS-Verified`)">'
    sanitized = sanitize_dom_output(xss_payload)
    assert "<iframe" not in sanitized
    assert "&lt;iframe" in sanitized


# 3. IDOR Ownership Verification Test
class MockResourceService:
    def __init__(self, resources: dict):
        self._resources = resources

    def get_resource(self, authenticated_user_id: int, requested_resource_id: int) -> dict:
        record = self._resources.get(requested_resource_id)
        if not record:
            raise LookupError("Resource not found")
        if record["owner_user_id"] != authenticated_user_id:
            raise PermissionError("Access denied: Subject does not own this resource")
        return record

def test_idor_unauthorized_access_blocked():
    mock_baskets = {
        1: {"owner_user_id": 1, "items": ["Item A"]},
        2: {"owner_user_id": 2, "items": ["Item B"]}
    }
    service = MockResourceService(mock_baskets)
    assert service.get_resource(authenticated_user_id=1, requested_resource_id=1)["items"] == ["Item A"]
    with pytest.raises(PermissionError):
        service.get_resource(authenticated_user_id=1, requested_resource_id=2)