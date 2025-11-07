# AES_CBC Decryption - LOCKED File

This script decrypts the LOCKED file using AES_CBC encryption with a partially known key.

## Problem

The LOCKED file is encrypted using:
- **Encryption:** AES_CBC mode
- **IV:** 16 NULL bytes (`\x00` * 16)
- **Encoding:** Base64 encoded, then hex-encoded ASCII
- **Partial Key:** `6c7578696f5f756e6c6f636b735f34xx` (last 2 hex digits unknown)

## Solution

The script brute-forces the last 2 hex digits (00-ff) to find the correct key and decrypt the file.

## Setup

```bash
pip install pycryptodome
```

## Usage

1. The `LOCKED` file is included in this repository
2. Run the script:
```bash
python aes_decrypt.py
```

The script will:
- Decode the base64-encoded LOCKED file
- Extract the hex-encoded ciphertext
- Try all 256 possible key combinations
- Save the decrypted file as `RunMe.exe` when found

## Key Insight

The LOCKED file format is:
1. Base64 encoded text
2. After base64 decode → ASCII string containing hex characters
3. Extract hex characters → hex string
4. Convert hex to bytes → actual ciphertext
5. Decrypt with AES_CBC

## Result

- **Key Found:** `6c7578696f5f756e6c6f636b735f34e3`
- **Output:** `RunMe.exe` (PE32 executable)

