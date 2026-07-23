# 🛡️ CipherGuard - Secure File Encryption & Decryption System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask_3.0%2B-green.svg)](https://flask.palletsprojects.org/)
[![Security](https://img.shields.io/badge/Encryption-AES--128_Fernet-neon.svg)](https://cryptography.io/)
[![UI/UX](https://img.shields.io/badge/Theme-Cyberpunk_Glassmorphism-purple.svg)](#ui-design--theme)
[![License](https://img.shields.io/badge/License-MIT-brightgreen.svg)](LICENSE)

An enterprise-grade, modern, full-stack **Cyber Security File Encryption & Decryption Web Application** engineered using **Python (Flask)**, **Cryptography (Fernet Symmetric AES-128)**, and a **Cyberpunk Glassmorphic Frontend**. 

Designed for high data confidentiality, zero-log processing, and seamless user interaction.

---

## 📌 Project Overview & Problem Statement

### 🔴 The Problem
In modern digital communications, transmitting confidential files (financial spreadsheets, legal contracts, proprietary code, personal documents, and images) over untrusted networks poses severe risks of data interception, man-in-the-middle (MITM) attacks, and unauthorized access.

### 🟢 The Solution
**CipherGuard** provides a lightweight, local-first cryptographic system that allows users to convert any binary or text file into an unreadable ciphertext using **Fernet 256-bit symmetric encryption** before sharing. Only recipients possessing the exact secret key can restore the original file structure byte-for-byte.

---

## 🚀 Key Features

- **🔒 Military-Grade Encryption**: Powered by Python's `cryptography` library utilizing Fernet (AES-128 in CBC mode with HMAC SHA-256 signatures).
- **📂 Universal File Support**: Encrypts any binary or text file format including `.txt`, `.pdf`, `.docx`, `.xlsx`, `.png`, `.jpg`, `.zip`, `.mp4`, `.exe`.
- **✨ Cyberpunk Glassmorphic UI**: High-end dark theme featuring neon glow accents, animated grid background, glowing shield widgets, and glass panel blur.
- **⚡ Drag-and-Drop Dropzones**: Intuitive drag-and-drop interface with live file size calculation and file pill previews.
- **🗝️ Automated Key Management**: Auto-generates random 256-bit URL-safe base64 keys or accepts custom secret strings.
- **📄 One-Click Key File Export**: Option to download keys as `.key` text files for easy storage.
- **📊 Real-Time Progress Bar**: Simulated processing status overlay (`Uploading...` -> `Encrypting...` -> `Completed`).
- **📋 Clipboard Integration**: One-click key copying with toast notification confirmation.
- **🛡️ Zero Data Retention**: Temporary file uploads are automatically cleaned up post-processing to eliminate server data leakage.
- **📱 Fully Responsive**: Flawless execution across mobile, tablet, and widescreen monitor resolutions.

---

## 🛠️ Technology Stack

| Layer | Technologies Used |
| :--- | :--- |
| **Backend Core** | Python 3.10+, Flask 3.0+ |
| **Cryptographic Engine** | `cryptography.fernet.Fernet` (AES-128-CBC + HMAC-SHA256) |
| **Frontend Framework** | HTML5 (Semantic), Vanilla CSS3 (Custom Grid & Animations) |
| **Client-Side Logic** | JavaScript ES6+ (Fetch AJAX, Drag & Drop API, Clipboard API) |
| **Icons & Fonts** | FontAwesome 6 Pro Icons, Google Fonts (Orbitron, Inter, Fira Code) |
| **Version Control** | Git, GitHub |

---

## 📁 Directory & Folder Structure

```text
file-encryption-decryption/
│
├── app.py                      # Flask web server & REST API routes
├── encrypt.py                  # Core AES/Fernet encryption module
├── decrypt.py                  # Core Fernet decryption & restoration module
├── test_encryption.py          # Automated integration & hash verification script
├── requirements.txt            # Python package dependencies
├── README.md                   # Complete documentation & GitHub setup guide
├── .gitignore                  # Excludes venv, keys, and temporary uploads
│
├── templates/
│   └── index.html              # Cyberpunk dashboard semantic HTML5 template
│
├── static/
│   ├── style.css               # Glassmorphism & cyber grid design system
│   └── script.js               # AJAX, progress bars, dropzone & toast alerts
│
├── uploads/                    # Temporary raw upload storage (Auto-scrubbed)
├── encrypted_files/            # Storage destination for generated .enc files
└── decrypted_files/            # Storage destination for restored original files
```

---

## 💻 Installation & Setup Guide (Step-by-Step for Beginners)

Follow these exact steps on **Windows** using Command Prompt or PowerShell:

### Step 1: Clone or Open Project Directory
Open terminal and navigate to the project directory:
```bash
cd file-encryption-decryption
```

### Step 2: Create a Python Virtual Environment
Creating a virtual environment isolates project dependencies:
```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment
On Windows Command Prompt or PowerShell:
```bash
venv\Scripts\activate
```
*(You will see `(venv)` appear at the beginning of your command prompt line).*

### Step 4: Install Project Dependencies
Install all required libraries (`Flask` and `cryptography`):
```bash
pip install -r requirements.txt
```

### Step 5: Launch the Application
Start the Flask development web server:
```bash
python app.py
```

### Step 6: Open in Browser
Open your browser and navigate to:
```text
http://127.0.0.1:5000
```

---

## 🧪 Testing & Verification

Run the built-in integrity test suite to verify cryptographic correctness and SHA-256 byte matching:

```bash
python test_encryption.py
```

### Expected Test Output:
```text
==========================================================
  RUNNING CIPHERGUARD CORE CRYPTOGRAPHY SUITE TESTS       
==========================================================

[TESTING] File type: sample.txt
  -> Original File Hash (SHA-256): f7a61e229b38c064...
  -> Encrypted File Saved: sample.txt.enc
  -> Secret Key Generated: fHcOiFCW4VTRWDqT...
  -> Restored File Hash (SHA-256): f7a61e229b38c064...
  [SUCCESS] SHA-256 hashes match perfectly! Integrity verified.

==========================================================
  ALL CRYPTOGRAPHY INTEGRITY TESTS PASSED SUCCESSFULLY!    
==========================================================
```

---

## 🐙 Complete GitHub Upload Guide (From Scratch)

Follow this step-by-step guide to push this project to your GitHub profile for your internship resume.

### 1. Install Git
Download and install Git for Windows from: [https://git-scm.com/download/win](https://git-scm.com/download/win).

### 2. Create a New Repository on GitHub
1. Log in to your [GitHub Account](https://github.com).
2. Click the **"+"** button at the top right -> **New repository**.
3. Name your repository: `file-encryption-decryption`.
4. Keep it **Public**.
5. Do NOT check "Initialize with README" (we already have a complete README).
6. Click **Create repository**.
7. Copy your repository URL (e.g., `https://github.com/YOUR_USERNAME/file-encryption-decryption.git`).

### 3. Initialize Git & Push Commands
In your project terminal (`file-encryption-decryption`), run the following commands sequentially:

```bash
# 1. Initialize local Git tracking in the folder
git init

# 2. Add all files to the staging area
git add .

# 3. Create your first commit message
git commit -m "Initial Commit: Complete Cyber Security File Encryption & Decryption System"

# 4. Rename default branch to 'main'
git branch -M main

# 5. Link local repository to your remote GitHub repository
git remote add origin https://github.com/YOUR_USERNAME/file-encryption-decryption.git

# 6. Push your code to GitHub
git push -u origin main
```

### Command Explanations for Internship Interview:
- `git init`: Initializes an empty Git repository in your current folder.
- `git add .`: Stages all untracked and modified files for commit.
- `git commit -m "..."`: Saves a snapshot of your staged changes with a descriptive message.
- `git branch -M main`: Ensures your primary branch is named `main` in accordance with modern standards.
- `git remote add origin <URL>`: Sets the remote URL destination for pushing your commits.
- `git push -u origin main`: Uploads local commits to the remote `main` branch and sets upstream tracking.

---

## 📸 Screenshots & Video Recording Guide

### Recommended Screenshots to Capture for Portfolio / LinkedIn:
1. **Hero Section**: Capture glowing shield, cyber stats, and navigation bar.
2. **Encryption Workspace**: Show a file uploaded in dropzone with generated key and download buttons.
3. **Decryption Workspace**: Show encrypted file upload, secret key input, and restored file download button.
4. **Features Matrix**: Capture glassmorphic feature cards.
5. **Toast Notifications**: Capture success toast alerts.

### 🎥 Demo Video Recording Steps (1-Minute Video):
1. **Introduction (0:00 - 0:10)**: Show homepage hero section and scroll down to the Security Workspace.
2. **File Encryption (0:10 - 0:35)**: Drag a test `.txt` or `.png` file into the Encryption dropzone, click "Encrypt File Now", show progress animation, copy the generated key, and click "Download Encrypted File".
3. **File Decryption (0:35 - 0:55)**: Switch to "Decrypt File" tab, drop the `.enc` file, paste the secret key, click "Decrypt & Restore File", download the restored file, and open it to demonstrate byte-for-byte restoration.
4. **Conclusion (0:55 - 1:00)**: Show terminal running automated tests with 100% pass output.

---

## 🔐 Security Considerations & Architecture

- **Authenticated Encryption**: Fernet ensures that data cannot be tampered with in transit. If an attacker modifies even 1 byte of the encrypted file, decryption fails immediately with an `InvalidToken` signature error.
- **Random IV Initialization**: Every Fernet encryption operation uses a cryptographically secure 128-bit Initialization Vector (IV) ensuring identical files produce completely different ciphertexts every run.
- **Sanitized Upload Filenames**: Utilizes `werkzeug.utils.secure_filename` to prevent path traversal attacks (`../` vulnerability).

---

## 🚀 Future Enhancements

- [ ] **Password-Derived Keys**: Add PBKDF2 / Argon2 key derivation from user master passwords.
- [ ] **Asymmetric Cryptography**: Support RSA public/private key pairs for multi-user secure exchanges.
- [ ] **Database & User Auth**: Integrate PostgreSQL & Flask-Login for cloud file management.
- [ ] **AES-256-GCM Mode**: Extend cipher selection to authenticated Galois/Counter Mode.

---

## 📜 License & Credits

This project is licensed under the **MIT License**.

**Developed as a Cyber Security Internship Project.**  
*Demonstrating Full-Stack Web Development, Modern UI/UX Engineering, and Applied Cryptography.*
