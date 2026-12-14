"""Problem 1: Caesar cipher encryption and decryption (standard library only)."""

def transform(text: str, shift: int) -> str:
    """Shift ASCII letters, preserving case and leaving other characters unchanged."""
    result = []
    for char in text:
        if "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        elif "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(char)
    return "".join(result)


def encrypt(plaintext: str, shift: int) -> str:
    return transform(plaintext, shift)


def decrypt(ciphertext: str, shift: int) -> str:
    return transform(ciphertext, -shift)


if __name__ == "__main__":
    plaintext, shift = "Meet me at 10!", 3
    ciphertext = encrypt(plaintext, shift)
    print("Algorithm: Caesar cipher")
    print(f"Input plaintext: {plaintext}")
    print(f"Shift: {shift}")
    print(f"Ciphertext: {ciphertext}")
    print(f"Decrypted text: {decrypt(ciphertext, shift)}")
