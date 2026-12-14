"""Problem 4: RSA-OAEP encryption/decryption with generated 2048-bit keys.

Install dependency: python -m pip install cryptography
OAEP with SHA-256 is used for encryption padding. A short message fits the
maximum OAEP plaintext size for this key.
"""
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def encrypt(public_key, plaintext: bytes) -> bytes:
    return public_key.encrypt(
        plaintext,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None),
    )


def decrypt(private_key, ciphertext: bytes) -> bytes:
    return private_key.decrypt(
        ciphertext,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None),
    )


if __name__ == "__main__":
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    plaintext = b"RSA lab sample"
    ciphertext = encrypt(public_key, plaintext)
    print("Algorithm: RSA-2048-OAEP (SHA-256)")
    print(f"Input plaintext: {plaintext.decode('utf-8')}")
    print(f"Ciphertext length: {len(ciphertext)} bytes")
    print(f"Ciphertext (hex): {ciphertext.hex()}")
    print(f"Decrypted text: {decrypt(private_key, ciphertext).decode('utf-8')}")
