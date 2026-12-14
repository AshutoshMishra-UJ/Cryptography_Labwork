# Cryptography and Network Security Lab Exam Solutions

This folder contains one commented Python source file for each of the six
questions in the attached lab record.

## Run the solutions

Run a file from this folder with Python 3:

    python Problem_1_Caesar.py
    python Problem_2_DES.py
    python Problem_3_AES.py
    python Problem_4_RSA.py
    python Problem_5_Diffie_Hellman.py
    python Problem_6_SHA1.py

Problems 1, 5, and 6 use only the Python standard library. Problems 2, 3, and 4
use the cryptography package; install it with:

    python -m pip install cryptography

The run_output folder contains the exact output captured from running each
script. The execution_screenshots folder contains image captures of those
console outputs, including the Python command used for each run.

## Notes about the algorithms

- DES is implemented through the cryptography TripleDES primitive with all
  three DES keys equal. E-D-E with the same key reduces exactly to single DES.
  A fixed CBC IV and sample key make this lab run reproducible.
- AES uses AES-256 in GCM mode, which provides encryption and integrity
  verification. The fixed nonce exists only to make the sample reproducible.
- RSA uses a newly generated 2048-bit key pair and OAEP with SHA-256.
- Diffie-Hellman uses small textbook values so the exchange is easy to follow;
  the parameters are not production-safe.
- SHA-1 is included to satisfy the lab question. It is collision-broken and
  should not be selected for security-sensitive uses.

DES, fixed IVs/nonces, and small Diffie-Hellman parameters are demonstrations,
not recommendations for real systems.
