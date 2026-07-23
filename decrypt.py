"""
Cyber Security File Decryption Module
=====================================
This module handles symmetric decryption of files encrypted with Fernet symmetric cipher.
It requires the exact secret key used during encryption.

Author: Senior Cyber Security Engineer
Project: Secure File Encryption & Decryption System
"""

import os
from cryptography.fernet import Fernet, InvalidToken


def decrypt_file(encrypted_file_path, key, output_dir="decrypted_files"):
    """
    Decrypts an encrypted (.enc) file using the provided secret key.
    
    Args:
        encrypted_file_path (str): Path to the encrypted file.
        key (bytes or str): Secret cryptographic key matching the encryption key.
        output_dir (str): Destination folder for restored files.
        
    Returns:
        dict: Information containing decrypted file path, filename, status, and message.
    """
    if not os.path.exists(encrypted_file_path):
        raise FileNotFoundError(f"Encrypted file '{encrypted_file_path}' not found.")

    if not key:
        raise ValueError("Decryption key is required.")

    # Convert key string to bytes if needed
    if isinstance(key, str):
        key_bytes = key.strip().encode("utf-8")
    else:
        key_bytes = key.strip()

    # Initialize Fernet cipher with key
    try:
        fernet = Fernet(key_bytes)
    except Exception as e:
        raise ValueError("Invalid Key Format: The provided key is not a valid 32-byte base64 Fernet key.")

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Read encrypted data
    with open(encrypted_file_path, "rb") as encrypted_file:
        encrypted_data = encrypted_file.read()

    # Perform decryption
    try:
        decrypted_data = fernet.decrypt(encrypted_data)
    except InvalidToken:
        raise ValueError("Decryption Failed: Invalid Secret Key or Corrupted File! Ensure you are using the exact key generated during encryption.")
    except Exception as e:
        raise ValueError(f"Decryption Error: {str(e)}")

    # Determine original file name (strip .enc extension if present)
    filename = os.path.basename(encrypted_file_path)
    if filename.endswith(".enc"):
        original_filename = filename[:-4]
    else:
        original_filename = f"decrypted_{filename}"

    output_filepath = os.path.join(output_dir, original_filename)

    # Write decrypted content back to disk
    with open(output_filepath, "wb") as decrypted_file:
        decrypted_file.write(decrypted_data)

    return {
        "status": "success",
        "decrypted_filepath": output_filepath,
        "decrypted_filename": original_filename,
        "message": "File decrypted and restored successfully!"
    }


if __name__ == "__main__":
    print("Decryption module loaded successfully.")
