"""Problem 5: finite-field Diffie-Hellman shared-secret demonstration.

The small public parameters make the arithmetic visible for a lab exercise.
They are not safe for production; real systems use vetted, large groups.
"""

def public_value(generator: int, private_exponent: int, prime: int) -> int:
    return pow(generator, private_exponent, prime)


def shared_secret(peer_public: int, private_exponent: int, prime: int) -> int:
    if not 1 < peer_public < prime:
        raise ValueError("Peer public value must be between 2 and p - 1.")
    return pow(peer_public, private_exponent, prime)


if __name__ == "__main__":
    # Small textbook values: p=23, g=5; private exponents are Alice=6, Bob=15.
    prime, generator = 23, 5
    alice_private, bob_private = 6, 15
    alice_public = public_value(generator, alice_private, prime)
    bob_public = public_value(generator, bob_private, prime)
    alice_secret = shared_secret(bob_public, alice_private, prime)
    bob_secret = shared_secret(alice_public, bob_private, prime)
    print("Algorithm: finite-field Diffie-Hellman")
    print(f"Public prime p: {prime}")
    print(f"Public generator g: {generator}")
    print(f"Alice public value: {alice_public}")
    print(f"Bob public value: {bob_public}")
    print(f"Alice computed shared secret: {alice_secret}")
    print(f"Bob computed shared secret: {bob_secret}")
    print(f"Shared secrets match: {alice_secret == bob_secret}")
