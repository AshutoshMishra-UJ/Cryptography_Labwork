# Run the Cryptography Lab Solutions Locally

These six Python programs demonstrate the experiments listed in the lab record.
Run each program from the repository root. The program prints its sample input,
encrypted result or digest, and (where applicable) the decrypted text or shared
secret to the terminal.

## Requirements

- Python 3.9 or newer
- The cryptography package for the DES, AES, and RSA examples

Install the dependency from PowerShell, Command Prompt, macOS Terminal, or
Linux shell:

    python -m pip install cryptography

On systems where the Python command is python3, use:

    python3 -m pip install cryptography

## Run one experiment

From the repository root, for example:

    python Lab_Exam_Solutions/Problem_1_Caesar.py

Change the filename to run another experiment:

- Problem_1_Caesar.py
- Problem_2_DES.py
- Problem_3_AES.py
- Problem_4_RSA.py
- Problem_5_Diffie_Hellman.py
- Problem_6_SHA1.py

Use python3 instead of python if that is how Python is installed on your
system.

## Run all six experiments

In PowerShell:

    Get-ChildItem Lab_Exam_Solutions/Problem_*.py | Sort-Object Name | ForEach-Object {
        python $_.FullName
        Write-Output ""
    }

In macOS or Linux shell:

    for file in Lab_Exam_Solutions/Problem_*.py; do
      python3 "$file"
      printf '\n'
    done

Problems 1, 5, and 6 use only the Python standard library. The run_output
subfolder contains captured sample output, and execution_screenshots contains
PNG images of the console output from running each program.

## Algorithm notes

- DES is expressed using the cryptography TripleDES primitive with all three
  keys equal, which is mathematically equivalent to single DES. DES and its
  fixed demonstration IV are for coursework only, not real data.
- AES uses AES-256-GCM. Its fixed nonce makes the sample reproducible; never
  reuse a GCM nonce with the same key in a real application.
- RSA uses a generated 2048-bit key and OAEP with SHA-256.
- Diffie-Hellman uses small textbook parameters for clarity; they are not
  suitable for production.
- SHA-1 is included because the lab asks for it. It is collision-broken and
  should not be selected for security-sensitive applications.
