"""Problem 6: calculate the SHA-1 digest of a string (standard library only).

SHA-1 is provided for the lab requirement. It is collision-broken and should not
be chosen for security-sensitive integrity or signature applications.
"""
import hashlib


def sha1_hex(message: str) -> str:
    return hashlib.sha1(message.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    message = "Cryptography Lab"
    print("Algorithm: SHA-1")
    print(f"Input string: {message}")
    print(f"SHA-1 hex digest: {sha1_hex(message)}")
