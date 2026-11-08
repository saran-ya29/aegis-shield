import pytest
from cryptography.fernet import InvalidToken
from src.data_protection import (
    generate_key,
    encrypt_field,
    decrypt_field,
    mask_bank_account,
    mask_salary,
)


@pytest.fixture
def master_key():
    return generate_key()


@pytest.fixture
def wrong_key():
    return generate_key()


# 1. Round-trip Encryption & Decryption
def test_field_encryption_decryption(master_key):
    raw_salary = "85000.00"
    ciphertext = encrypt_field(raw_salary, master_key)

    assert ciphertext != raw_salary
    assert raw_salary not in ciphertext

    decrypted = decrypt_field(ciphertext, master_key)
    assert decrypted == raw_salary


# 2. Strict Decryption Failure on Wrong Key
def test_decryption_with_wrong_key_fails(master_key, wrong_key):
    bank_iban = "GB29NWBK60161331926819"
    ciphertext = encrypt_field(bank_iban, master_key)

    with pytest.raises(InvalidToken):
        decrypt_field(ciphertext, wrong_key)


# 3. Tamper Resistance
def test_tampered_ciphertext_fails(master_key):
    ciphertext = encrypt_field("Confidential Data", master_key)
    tampered = ciphertext[:-4] + "AAAA"

    with pytest.raises(InvalidToken):
        decrypt_field(tampered, master_key)


# 4. Bank Account Display Masking
def test_mask_bank_account():
    iban = "GB29NWBK60161331926819"
    masked = mask_bank_account(iban)

    assert masked.endswith("6819")
    assert masked.startswith("******************")
    assert len(masked) == len(iban)


# 5. Role-Based Salary Masking
def test_mask_salary_by_role():
    salary = 95000.50

    # Non-HR roles receive masked view
    assert mask_salary(salary, role="EMPLOYEE") == "$***,***"
    assert mask_salary(salary, role="MANAGER") == "$***,***"

    # HR role receives unmasked formatted view
    assert mask_salary(salary, role="HR") == "$95,000.50"