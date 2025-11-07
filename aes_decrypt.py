#!/usr/bin/env python3
"""
AES_CBC Decryption Script
Based on the working solution approach
"""

from base64 import b64decode
from binascii import unhexlify
from Crypto.Cipher import AES

# Read LOCKED file
raw = open("LOCKED", "rb").read()

# Decode base64
once = b64decode(b"".join(raw.split()), validate=True)

# Extract hex string from decoded data
hexstr = "".join(ch for ch in once.decode('ascii', errors='ignore') if ch in "0123456789abcdefABCDEF")

# Convert hex string to bytes (the actual ciphertext)
cipher = unhexlify(hexstr)

base = "6c7578696f5f756e6c6f636b735f34"
iv = b"\x00" * 16

print("=" * 60)
print("AES_CBC Decryption Tool")
print("=" * 60)
print(f"Cipher size: {len(cipher)} bytes")
print(f"Brute forcing last 2 hex digits...")
print("=" * 60)

for i in range(256):
    key = unhexlify(base + format(i, '02x'))
    
    # AES key must be 16, 24, or 32 bytes
    if len(key) not in (16, 24, 32):
        continue
    
    # Decrypt
    pt = AES.new(key, AES.MODE_CBC, iv=iv).decrypt(cipher)
    
    # Remove padding
    pad = pt[-1]
    if 1 <= pad <= 16 and pt.endswith(bytes([pad]) * pad):
        pt = pt[:-pad]
    
    # Check for PE executable signature
    if pt.startswith(b"MZ"):
        open("RunMe.exe", "wb").write(pt)
        print(f"\n✓ SUCCESS! Key found: {base + format(i, '02x')}")
        print(f"  Last two digits: {format(i, '02x')}")
        print(f"  Wrote RunMe.exe ({len(pt)} bytes)")
        print(f"  First 16 bytes (hex): {pt[:16].hex()}")
        break
    
    # Progress indicator
    if (i + 1) % 32 == 0:
        print(f"  Progress: {i+1}/256...", end='\r')
else:
    print(f"\n✗ Key not found after trying all 256 combinations")
