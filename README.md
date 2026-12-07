# RSA Encryption from Scratch

A simple Python project that implements RSA encryption and decryption manually, including key generation, encryption, and decryption.

> The final version used for this project is: `RSA_from_scratch_v1.py`

## Team Members

- Suhaib Shawki Khairallah Dakhalallah - sec2
- Mohamed Hussein Mohamed Hassan - sec4
- Abdelrahman Mohamed Abdelrahman El-Sayed - sec3

## Requirements

- Python 3 installed.
- No external libraries are required.
- Run the command from the project directory.

## Running the Program

The program requires three inputs:

1. A prime number `p`.
2. A different prime number `q`.
3. The message to encrypt, enclosed in quotation marks.

### Windows

```powershell
py RSA_from_scratch_v1.py 61 53 "Hello world"
```

### Linux or macOS

```bash
python3 RSA_from_scratch_v1.py 61 53 "Hello world"
```

## Example Output

The program displays:

- `Public Key`: The public key `(e, n)`.
- `Private Key`: The private key `(d, n)`.
- `Original`: The original message.
- `Encrypted`: The encrypted character values.
- `Decrypted`: The decrypted message.
- `Successful`: `True` when encryption and decryption are successful.

## Previous Experiment

![RSA experiment running in Windows PowerShell](images/run.png)

## Notes

- `p` and `q` must be different prime numbers.
- The product `p * q` must be greater than 127.
