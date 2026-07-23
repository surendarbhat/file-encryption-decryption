"""
Automated Integration Test Suite for CipherGuard System
======================================================
Tests Fernet encryption & decryption against multiple sample file types:
- Plaintext (.txt)
- Binary PNG image (.png)
- ZIP archive (.zip)
- PDF document simulation (.pdf)

Validates SHA-256 hash match between original and restored files.
Validates security key mismatch error handling.
"""

import os
import sys
import hashlib
from encrypt import encrypt_file, generate_key
from decrypt import decrypt_file


def calculate_sha256(filepath):
    """Calculates SHA-256 hash of a file for integrity check."""
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while chunk := f.read(8192):
            sha256.update(chunk)
    return sha256.hexdigest()


def run_tests():
    print("==========================================================")
    print("  RUNNING CIPHERGUARD CORE CRYPTOGRAPHY SUITE TESTS       ")
    print("==========================================================")

    test_dir = os.path.join(os.path.dirname(__file__), "test_data")
    os.makedirs(test_dir, exist_ok=True)

    # 1. Create sample files of various formats
    samples = {
        "sample.txt": b"Hello Cyber Security Internship! This is a confidential test message.",
        "sample.png": b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89",
        "sample.zip": b"PK\x03\x04\x14\x00\x00\x00\x00\x00SampleZipArchiveContentForTestingEncryption",
        "sample.pdf": b"%PDF-1.4 %CyberSecurityTestDocument"
    }

    all_passed = True

    for filename, content in samples.items():
        print(f"\n[TESTING] File type: {filename}")
        
        # Write sample file
        orig_path = os.path.join(test_dir, filename)
        with open(orig_path, "wb") as f:
            f.write(content)

        orig_hash = calculate_sha256(orig_path)
        print(f"  -> Original File Hash (SHA-256): {orig_hash[:16]}...")

        # Step A: Encrypt File
        enc_result = encrypt_file(orig_path)
        enc_path = enc_result['encrypted_filepath']
        secret_key = enc_result['key']
        print(f"  -> Encrypted File Saved: {enc_result['encrypted_filename']}")
        print(f"  -> Secret Key Generated: {secret_key[:16]}...")

        # Step B: Decrypt File with correct key
        dec_result = decrypt_file(enc_path, secret_key, output_dir=os.path.join(test_dir, "restored"))
        restored_path = dec_result['decrypted_filepath']
        restored_hash = calculate_sha256(restored_path)
        print(f"  -> Restored File Hash (SHA-256): {restored_hash[:16]}...")

        # Verify Integrity
        if orig_hash == restored_hash:
            print("  [SUCCESS] SHA-256 hashes match perfectly! Integrity verified.")
        else:
            print("  [FAIL] Hashes do not match!")
            all_passed = False

        # Step C: Decrypt with Wrong Key (Verify error handling)
        wrong_key = generate_key().decode('utf-8')
        try:
            decrypt_file(enc_path, wrong_key)
            print("  [FAIL] Expected InvalidToken error, but decryption succeeded!")
            all_passed = False
        except ValueError as ve:
            print(f"  [SUCCESS] Security check passed: Rejecting wrong key. ('{ve}')")

    print("\n==========================================================")
    if all_passed:
        print("  ALL CRYPTOGRAPHY INTEGRITY TESTS PASSED SUCCESSFULLY!    ")
    else:
        print("  TESTS FAILED!")
    print("==========================================================")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(run_tests())
