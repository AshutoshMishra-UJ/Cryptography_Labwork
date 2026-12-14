"""Problem 3: AES-256 encryption/decryption with authenticated GCM mode.

Install dependency: python -m pip install cryptography
The nonce is fixed only for this reproducible lab demonstration. Never reuse a
GCM nonce with the same key in a real application.
"""
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt(plaintext: bytes, key: bytes, nonce: bytes) -> bytes:
    if len(key) not in (16, 24, 32):
        raise ValueError("AES keys must contain 16, 24, or 32 bytes.")
    if len(nonce) != 12:
        raise ValueError("This GCM example uses a 12-byte nonce.")
    return AESGCM(key).encrypt(nonce, plaintext, None)


def decrypt(ciphertext: bytes, key: bytes, nonce: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ciphertext, None)


if __name__ == "__main__":
    key = bytes.fromhex("000102030405060708090a0b0c0d0e0f" "101112131415161718191a1b1c1d1e1f")
    nonce = bytes.fromhex("000000000000000000000001")
    plaintext = b"AES lab sample"
    encrypted = encrypt(plaintext, key, nonce)
    print("Algorithm: AES-256-GCM (cryptography)")
    print(f"Key (hex): {key.hex()}")
    print(f"Nonce (hex): {nonce.hex()}")
    print(f"Input plaintext: {plaintext.decode('utf-8')}")
    print(f"Ciphertext || tag (hex): {encrypted.hex()}")
    print(f"Decrypted text: {decrypt(encrypted, key, nonce).decode('utf-8')}")
