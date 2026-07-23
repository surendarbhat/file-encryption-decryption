"""
Flask Application Core - Secure File Encryption & Decryption System
==================================================================
Serves the web dashboard and REST API endpoints for user file uploads,
encryption processing, decryption processing, and secure file downloads.

Author: Senior Cyber Security Engineer
Project: Secure File Encryption & Decryption System
"""

import os
import io
from flask import Flask, render_template, request, jsonify, send_from_directory, send_file
from werkzeug.utils import secure_filename

# Import local custom encryption and decryption modules
from encrypt import encrypt_file, generate_key
from decrypt import decrypt_file

# Initialize Flask web application
app = Flask(__name__)

# Configure maximum file upload size (64 Megabytes)
app.config['MAX_CONTENT_LENGTH'] = 64 * 1024 * 1024

# Base directory configuration
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOADS_DIR = os.path.join(BASE_DIR, 'uploads')
ENCRYPTED_DIR = os.path.join(BASE_DIR, 'encrypted_files')
DECRYPTED_DIR = os.path.join(BASE_DIR, 'decrypted_files')

# Ensure required directories exist at startup
for directory in [UPLOADS_DIR, ENCRYPTED_DIR, DECRYPTED_DIR]:
    os.makedirs(directory, exist_ok=True)


@app.route('/')
def home():
    """
    Renders the primary Cyber Security Web Application Dashboard.
    """
    return render_template('index.html')


@app.route('/encrypt', methods=['POST'])
def handle_encrypt():
    """
    Endpoint for uploading and encrypting files.
    Accepts multipart/form-data with 'file' and optional custom 'key'.
    Returns JSON status and download URLs.
    """
    try:
        # Check if file was provided in request
        if 'file' not in request.files:
            return jsonify({'status': 'error', 'message': 'No file submitted. Please choose a file to encrypt.'}), 400

        file = request.files['file']
        if file.filename == '' or not file:
            return jsonify({'status': 'error', 'message': 'No file selected. Please choose a valid file.'}), 400

        # Optional user-provided key string
        user_key = request.form.get('key', '').strip()
        key_to_use = user_key if user_key else None

        # Sanitize filename and save to uploads folder
        original_filename = secure_filename(file.filename)
        if not original_filename:
            original_filename = "uploaded_file.bin"

        upload_filepath = os.path.join(UPLOADS_DIR, original_filename)
        file.save(upload_filepath)

        # Call encryption core module
        result = encrypt_file(upload_filepath, key=key_to_use, output_dir=ENCRYPTED_DIR)

        # Build response payload
        response = {
            'status': 'success',
            'message': 'File encrypted successfully!',
            'original_filename': result['original_filename'],
            'encrypted_filename': result['encrypted_filename'],
            'key': result['key'],
            'download_url': f"/download/encrypted_files/{result['encrypted_filename']}",
            'key_download_url': f"/download_key?key={result['key']}"
        }

        # Cleanup temporary uploaded original file
        if os.path.exists(upload_filepath):
            os.remove(upload_filepath)

        return jsonify(response), 200

    except ValueError as ve:
        return jsonify({'status': 'error', 'message': str(ve)}), 400
    except Exception as e:
        return jsonify({'status': 'error', 'message': f"Encryption error: {str(e)}"}), 500


@app.route('/decrypt', methods=['POST'])
def handle_decrypt():
    """
    Endpoint for uploading and decrypting encrypted files (.enc).
    Accepts multipart/form-data with 'file' and 'key' (or uploaded key file).
    Returns JSON status and download URL for restored file.
    """
    try:
        # Check if file was provided
        if 'file' not in request.files:
            return jsonify({'status': 'error', 'message': 'No encrypted file submitted.'}), 400

        file = request.files['file']
        if file.filename == '' or not file:
            return jsonify({'status': 'error', 'message': 'No file selected for decryption.'}), 400

        # Retrieve secret key either from text input or uploaded key file
        provided_key = request.form.get('key', '').strip()
        
        if 'key_file' in request.files and request.files['key_file'].filename != '':
            key_file = request.files['key_file']
            provided_key = key_file.read().decode('utf-8').strip()

        if not provided_key:
            return jsonify({'status': 'error', 'message': 'Decryption key is required. Please provide a key string or upload a .key file.'}), 400

        # Save uploaded encrypted file
        filename = secure_filename(file.filename)
        if not filename:
            filename = "encrypted_file.enc"

        upload_filepath = os.path.join(UPLOADS_DIR, filename)
        file.save(upload_filepath)

        # Call decryption core module
        result = decrypt_file(upload_filepath, key=provided_key, output_dir=DECRYPTED_DIR)

        # Build response payload
        response = {
            'status': 'success',
            'message': 'File decrypted and restored successfully!',
            'decrypted_filename': result['decrypted_filename'],
            'download_url': f"/download/decrypted_files/{result['decrypted_filename']}"
        }

        # Cleanup temporary uploaded encrypted file
        if os.path.exists(upload_filepath):
            os.remove(upload_filepath)

        return jsonify(response), 200

    except ValueError as ve:
        return jsonify({'status': 'error', 'message': str(ve)}), 400
    except Exception as e:
        return jsonify({'status': 'error', 'message': f"Decryption error: {str(e)}"}), 500


@app.route('/download/<folder>/<filename>')
def download_file(folder, filename):
    """
    Handles secure file downloads from allowed storage directories.
    """
    allowed_folders = {'encrypted_files': ENCRYPTED_DIR, 'decrypted_files': DECRYPTED_DIR}
    
    if folder not in allowed_folders:
        return jsonify({'status': 'error', 'message': 'Unauthorized directory access.'}), 403

    directory = allowed_folders[folder]
    safe_filename = secure_filename(filename)

    target_path = os.path.join(directory, safe_filename)
    if not os.path.exists(target_path):
        return jsonify({'status': 'error', 'message': 'Requested file not found or has expired.'}), 404

    return send_from_directory(directory, safe_filename, as_attachment=True)


@app.route('/download_key')
def download_key():
    """
    Generates an on-the-fly downloadable .key text file for the user.
    """
    key_text = request.args.get('key', '').strip()
    if not key_text:
        return jsonify({'status': 'error', 'message': 'No key provided.'}), 400

    buffer = io.BytesIO()
    buffer.write(key_text.encode('utf-8'))
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name='secret.key',
        mimetype='text/plain'
    )


@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'status': 'error', 'message': 'File size exceeds maximum allowed limit of 64MB.'}), 413


@app.errorhandler(404)
def page_not_found(error):
    return jsonify({'status': 'error', 'message': 'Resource not found.'}), 404


@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({'status': 'error', 'message': 'Internal server error occurred.'}), 500


if __name__ == '__main__':
    print("=========================================================")
    print("  CYBER SECURITY FILE ENCRYPTION & DECRYPTION SYSTEM    ")
    print("  Running on http://127.0.0.1:5000                     ")
    print("=========================================================")
    app.run(debug=True, host='127.0.0.1', port=5000)
