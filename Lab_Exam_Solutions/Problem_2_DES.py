"""Problem 2: DES encryption/decryption using cryptography's TripleDES primitive.

DES is the three-key EDE primitive with all three keys equal; that reduces
exactly to single DES. This uses the compatible TripleDES API in cryptography.
Install dependency: python -m pip install cryptography
DES and a fixed demo IV are for this lab only; they are not secure for real data.
"""
from cryptography.hazmat.primitives.ciphers import Cipher, modes
from cryptography.hazmat.decrepit.ciphers import algorithms
from cryptography.hazmat.primitives.padding import PKCS7


def _des_cipher(key: bytes, iv: bytes):
    if len(key) != 8:
        raise ValueError("A DES key must be exactly 8 bytes (including parity bits).")
    # E_K(D_K(E_K(block))) equals E_K(block) when all three keys are K.
    return Cipher(algorithms.TripleDES(key * 3), modes.CBC(iv))


def encrypt(plaintext: bytes, key: bytes) -> bytes:
    """Encrypt bytes with DES in CBC mode and a fixed demonstration IV."""
    if len(key) != 8:
        raise ValueError("A DES key must be exactly 8 bytes (including parity bits).")
    iv = b"12345678"  # Demonstration only; use a fresh random IV in real systems.
    padder = PKCS7(algorithms.TripleDES.block_size).padder()
    padded = padder.update(plaintext) + padder.finalize()
    encryptor = _des_cipher(key, iv).encryptor()
    return iv + encryptor.update(padded) + encryptor.finalize()


def decrypt(ciphertext: bytes, key: bytes) -> bytes:
    """Decrypt the IV-prefixed CBC ciphertext and remove PKCS#7 padding."""
    if len(key) != 8 or len(ciphertext) < 16 or (len(ciphertext) - 8) % 8:
        raise ValueError("Invalid DES key or ciphertext length.")
    iv, body = ciphertext[:8], ciphertext[8:]
    decryptor = _des_cipher(key, iv).decryptor()
    padded = decryptor.update(body) + decryptor.finalize()
    unpadder = PKCS7(algorithms.TripleDES.block_size).unpadder()
    return unpadder.update(padded) + unpadder.finalize()


if __name__ == "__main__":
    key, plaintext = b"8bytekey", b"DES lab sample"
    encrypted = encrypt(plaintext, key)
    print("Algorithm: DES-CBC (single-key EDE equivalence, cryptography)")
    print(f"Key (hex): {key.hex()}")
    print(f"Input plaintext: {plaintext.decode('utf-8')}")
    print(f"Ciphertext (IV || encrypted blocks, hex): {encrypted.hex()}")
    print(f"Decrypted text: {decrypt(encrypted, key).decode('utf-8')}")
