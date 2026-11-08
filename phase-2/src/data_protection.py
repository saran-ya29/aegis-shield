"""
Data Protection Module for Aegis Shield (Aura Workforce).
Provides symmetric field-level encryption (AES-128-CBC + HMAC via Fernet)
and display masking for sensitive employee attributes.
"""

from cryptography.fernet import Fernet, InvalidToken
from typing import Union


def generate_key() -> bytes:
    """Generates a URL-safe base64-encoded 32-byte Fernet key."""
    return Fernet.generate_key()


def encrypt_field(plaintext: Union[str, int, float], key: bytes) -> str:
    """Encrypts a sensitive value using Fernet symmetric encryption."""
    if plaintext is None:
        return ""
    fernet = Fernet(key)
    ciphertext = fernet.encrypt(str(plaintext).encode("utf-8"))
    return ciphertext.decode("utf-8")


def decrypt_field(ciphertext: str, key: bytes) -> str:
    """
    Decrypts a ciphertext string using the provided Fernet key.
    Raises InvalidToken if the key is incorrect or the ciphertext is tampered with.
    """
    if not ciphertext:
        return ""
    fernet = Fernet(key)
    return fernet.decrypt(ciphertext.encode("utf-8")).decode("utf-8")


def mask_bank_account(account_number: str) -> str:
    """
    Masks a bank account number, revealing only the last 4 characters.
    Example: 'GB29NWBK60161331926819' -> '******************6819'
    """
    cleaned = str(account_number).strip()
    if len(cleaned) <= 4:
        return "****"
    return "*" * (len(cleaned) - 4) + cleaned[-4:]


def mask_salary(amount: Union[str, int, float], role: str) -> str:
    """
    Applies role-based masking for compensation data.
    Only HR and privileged compensation administrators view raw amounts.
    """
    if role.upper() in ["HR", "PAYROLL_ADMIN"]:
        return f"${float(amount):,.2f}"
    return "$***,***"