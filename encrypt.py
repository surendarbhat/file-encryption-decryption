"""
Cyber Security File Encryption Module
=====================================
This module handles symmetric encryption of files using Python's 'cryptography' library.
It utilizes the Fernet algorithm (AES-128 in CBC mode with HMAC SHA-256 for authentication).

Author: Senior Cyber Security Engineer
Project: Secure File Encryption & Decryption System
"""

import os
from cryptography.fernet import Fernet


def generate_key(save_to_file=False, key_path="key.key"):
    """
    Generates a secure 256-bit Fernet encryption key.
    
    Args:
        save_to_file (bool): Option to write the key to a local key.key file.
        key_path (str): File path where the key should be saved if save_to_file is True.
        
    Returns:
        bytes: The raw generated key in URL-safe base64 encoding.
    """
    # Fernet.generate_key() creates a secure random 32-byte key encoded in Base64 (44 chars)
    key = Fernet.generate_key()
    
    if save_to_file:
        with open(key_path, "wb") as key_file:
            key_file.write(key)
            
    return key


def load_key(key_path="key.key"):
    """
    Loads an existing key from a file.
    
    Args:
        key_path (str): File path to read the key from.
        
    Returns:
        bytes: The loaded encryption key.
    """
    if not os.path.exists(key_path):
        raise FileNotFoundError(f"Key file '{key_path}' does not exist.")
        
    with open(key_path, "rb") as key_file:
        return key_file.read().strip()


def encrypt_file(file_path, key=None, output_dir="encrypted_files"):
    """
    Encrypts any file (txt, pdf, docx, png, zip, etc.) using Fernet symmetric encryption.
    
    Args:
        file_path (str): Absolute or relative path to the original unencrypted file.
        key (bytes or str, optional): Encryption key. If None, a new key is auto-generated.
        output_dir (str): Folder destination to save the encrypted file.
        
    Returns:
        dict: Information containing encrypted file path, output filename, key string, and key filename.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Source file '{file_path}' not found.")

    # Generate a new key if one is not provided
    if key is None:
        key_bytes = generate_key()
    elif isinstance(key, str):
        key_bytes = key.encode("utf-8")
    else:
        key_bytes = key

    # Initialize Fernet cipher with key
    try:
        fernet = Fernet(key_bytes)
    except Exception as e:
        raise ValueError(f"Invalid Fernet encryption key format: {str(e)}")

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Read original file content in binary mode
    with open(file_path, "rb") as original_file:
        original_data = original_file.read()

    # Encrypt the file data
    encrypted_data = fernet.encrypt(original_data)

    # Prepare output filename and target path
    original_filename = os.path.basename(file_path)
    output_filename = f"{original_filename}.enc"
    output_filepath = os.path.join(output_dir, output_filename)

    # Save encrypted data to target directory
    with open(output_filepath, "wb") as encrypted_file:
        encrypted_file.write(encrypted_data)

    key_str = key_bytes.decode("utf-8")

    return {
        "status": "success",
        "encrypted_filepath": output_filepath,
        "encrypted_filename": output_filename,
        "original_filename": original_filename,
        "key": key_str,
        "message": "File encrypted successfully!"
    }


if __name__ == "__main__":
    # Quick module check / standalone execution demo
    print("Testing encryption module standalone...")
    test_key = generate_key()
    print(f"Generated Key: {test_key.decode('utf-8')}")
