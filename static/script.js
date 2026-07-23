/**
 * CIPHERGUARD - CYBER SECURITY FILE ENCRYPTION & DECRYPTION SYSTEM
 * JavaScript Frontend Logic (AJAX, Drag & Drop, Copy Key, Toast Alerts)
 * 
 * Author: Senior Cyber Security Engineer
 * Project: Secure File Encryption & Decryption System
 */

// Selected files state storage
let selectedFiles = {
    encrypt: null,
    decrypt: null
};

// DOM Content Loaded Listener
document.addEventListener('DOMContentLoaded', () => {
    setupDragAndDrop('encrypt');
    setupDragAndDrop('decrypt');
});

/**
 * Tab Switcher between Encryption and Decryption modes
 */
function switchTab(mode) {
    const encryptTab = document.getElementById('tab-encrypt-btn');
    const decryptTab = document.getElementById('tab-decrypt-btn');
    const encryptPanel = document.getElementById('panel-encrypt');
    const decryptPanel = document.getElementById('panel-decrypt');

    if (mode === 'encrypt') {
        encryptTab.classList.add('active');
        decryptTab.classList.remove('active');
        encryptPanel.classList.add('active');
        decryptPanel.classList.remove('active');
    } else {
        decryptTab.classList.add('active');
        encryptTab.classList.remove('active');
        decryptPanel.classList.add('active');
        encryptPanel.classList.remove('active');
    }
}

/**
 * Drag and Drop Event Listener Setup
 */
function setupDragAndDrop(mode) {
    const dropzone = document.getElementById(`${mode}-dropzone`);
    const fileInput = document.getElementById(`${mode}-file-input`);

    ['dragenter', 'dragover'].forEach(eventName => {
        dropzone.addEventListener(eventName, (e) => {
            e.preventDefault();
            e.stopPropagation();
            dropzone.classList.add('dragover');
        }, false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropzone.addEventListener(eventName, (e) => {
            e.preventDefault();
            e.stopPropagation();
            dropzone.classList.remove('dragover');
        }, false);
    });

    dropzone.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;

        if (files.length > 0) {
            fileInput.files = files;
            handleFileSelect(mode);
        }
    });
}

/**
 * Handle File Selection (Manual or Drag & Drop)
 */
function handleFileSelect(mode) {
    const fileInput = document.getElementById(`${mode}-file-input`);
    const previewContainer = document.getElementById(`${mode}-file-preview`);
    const filenameDisplay = document.getElementById(`${mode}-filename-display`);
    const filesizeDisplay = document.getElementById(`${mode}-filesize-display`);
    const dropzoneContent = document.querySelector(`#${mode}-dropzone .dropzone-content`);

    if (fileInput.files.length > 0) {
        const file = fileInput.files[0];
        selectedFiles[mode] = file;

        filenameDisplay.textContent = file.name;
        filesizeDisplay.textContent = formatBytes(file.size);

        previewContainer.style.display = 'flex';
        dropzoneContent.style.display = 'none';
    }
}

/**
 * Remove Selected File from Dropzone
 */
function removeSelectedFile(mode) {
    const fileInput = document.getElementById(`${mode}-file-input`);
    const previewContainer = document.getElementById(`${mode}-file-preview`);
    const dropzoneContent = document.querySelector(`#${mode}-dropzone .dropzone-content`);

    fileInput.value = '';
    selectedFiles[mode] = null;

    previewContainer.style.display = 'none';
    dropzoneContent.style.display = 'block';
}

/**
 * Key File (.key) Upload Handler for Decryption
 */
function handleKeyFileSelect() {
    const keyFileInput = document.getElementById('decrypt-key-file-input');
    const keyTextInput = document.getElementById('decrypt-key-input');

    if (keyFileInput.files.length > 0) {
        const file = keyFileInput.files[0];
        const reader = new FileReader();

        reader.onload = function(e) {
            keyTextInput.value = e.target.result.trim();
            showToast('Key file loaded successfully!', 'success');
        };

        reader.readAsText(file);
    }
}

/**
 * Auto-generate Key Helper Trigger
 */
function autoGenerateKeyInput() {
    const keyInput = document.getElementById('encrypt-key-input');
    keyInput.value = '';
    showToast('Key left blank. Server will auto-generate a secure 256-bit Fernet key.', 'success');
}

/**
 * Encrypt Form AJAX Submission
 */
async function handleEncryptSubmit(event) {
    event.preventDefault();

    const fileInput = document.getElementById('encrypt-file-input');
    const keyInput = document.getElementById('encrypt-key-input');
    const resultsContainer = document.getElementById('encrypt-results');

    if (!fileInput.files || fileInput.files.length === 0) {
        showToast('Please select a file to encrypt.', 'error');
        return;
    }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);
    if (keyInput.value.trim() !== '') {
        formData.append('key', keyInput.value.trim());
    }

    showProgressOverlay('Encrypting file algorithm active...', 0);
    simulateProgress(10, 80, 500);

    try {
        const response = await fetch('/encrypt', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok && data.status === 'success') {
            updateProgress(100);
            setTimeout(() => {
                hideProgressOverlay();

                // Display Results
                document.getElementById('generated-key-display').value = data.key;
                document.getElementById('download-enc-file-btn').href = data.download_url;
                document.getElementById('download-key-file-btn').href = data.key_download_url;
                document.getElementById('encrypt-status-msg').textContent = data.message;

                resultsContainer.style.display = 'block';
                resultsContainer.scrollIntoView({ behavior: 'smooth' });

                showToast('Encryption complete! Download your key and encrypted file.', 'success');
            }, 600);
        } else {
            hideProgressOverlay();
            showToast(data.message || 'Encryption failed.', 'error');
        }
    } catch (err) {
        hideProgressOverlay();
        showToast('Network or server error during encryption.', 'error');
        console.error(err);
    }
}

/**
 * Decrypt Form AJAX Submission
 */
async function handleDecryptSubmit(event) {
    event.preventDefault();

    const fileInput = document.getElementById('decrypt-file-input');
    const keyInput = document.getElementById('decrypt-key-input');
    const resultsContainer = document.getElementById('decrypt-results');

    if (!fileInput.files || fileInput.files.length === 0) {
        showToast('Please select an encrypted file (.enc) to decrypt.', 'error');
        return;
    }

    if (!keyInput.value.trim()) {
        showToast('Decryption secret key is required.', 'error');
        return;
    }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);
    formData.append('key', keyInput.value.trim());

    showProgressOverlay('Verifying HMAC signature & decrypting payload...', 0);
    simulateProgress(10, 85, 400);

    try {
        const response = await fetch('/decrypt', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok && data.status === 'success') {
            updateProgress(100);
            setTimeout(() => {
                hideProgressOverlay();

                // Display Results
                document.getElementById('download-dec-file-btn').href = data.download_url;
                document.getElementById('decrypt-status-msg').textContent = data.message;

                resultsContainer.style.display = 'block';
                resultsContainer.scrollIntoView({ behavior: 'smooth' });

                showToast('Decryption complete! Original file restored.', 'success');
            }, 600);
        } else {
            hideProgressOverlay();
            showToast(data.message || 'Decryption failed. Ensure the key matches.', 'error');
        }
    } catch (err) {
        hideProgressOverlay();
        showToast('Network error during decryption.', 'error');
        console.error(err);
    }
}

/**
 * Progress Overlay Control Helpers
 */
function showProgressOverlay(statusText, initialPercent = 0) {
    const overlay = document.getElementById('processing-overlay');
    const textElem = document.getElementById('progress-status-text');
    
    textElem.textContent = statusText;
    updateProgress(initialPercent);
    overlay.style.display = 'flex';
}

function updateProgress(percent) {
    const fill = document.getElementById('progress-bar-fill');
    const percentageText = document.getElementById('progress-percentage');

    fill.style.width = `${percent}%`;
    percentageText.textContent = `${percent}%`;
}

function simulateProgress(start, target, duration) {
    let current = start;
    const step = (target - start) / (duration / 50);
    
    const interval = setInterval(() => {
        current += step;
        if (current >= target) {
            current = target;
            clearInterval(interval);
        }
        updateProgress(Math.round(current));
    }, 50);
}

function hideProgressOverlay() {
    document.getElementById('processing-overlay').style.display = 'none';
}

/**
 * Copy to Clipboard Helper
 */
function copyToClipboard(inputElementId) {
    const inputElement = document.getElementById(inputElementId);
    if (!inputElement || !inputElement.value) return;

    navigator.clipboard.writeText(inputElement.value).then(() => {
        showToast('Key copied to clipboard!', 'success');
    }).catch(err => {
        // Fallback for older browsers
        inputElement.select();
        document.execCommand('copy');
        showToast('Key copied to clipboard!', 'success');
    });
}

/**
 * Toast Alert Popup System
 */
function showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;

    const icon = type === 'success' ? 'fa-circle-check' : 'fa-circle-exclamation';

    toast.innerHTML = `
        <i class="fa-solid ${icon}"></i>
        <span>${message}</span>
    `;

    container.appendChild(toast);

    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(100%)';
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}

/**
 * Bytes Formatting Utility
 */
function formatBytes(bytes, decimals = 2) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const dm = decimals < 0 ? 0 : decimals;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i];
}
