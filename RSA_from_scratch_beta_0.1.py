
import sys
import random

# 1. Validate prime number
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


# 2. Generate random prime numbers
def generate_primes():
    while True:
        p = random.randint(11, 100)
        q = random.randint(11, 100)

        if p != q and is_prime(p) and is_prime(q):
            if p * q > 127:
                return p, q


# 3. Receive message from terminal
def get_inputs():
    if len(sys.argv) != 2:
        print('Usage: py RSA_from_scratch_beta_0.1.py "message"')
        sys.exit()

    message = sys.argv[1]

    return message


# 4. Calculate GCD
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# 5. Calculate Phi
def calculate_phi(p, q):
    return (p - 1) * (q - 1)


# 6. Choose e
def choose_e(phi):
    e = 2
    while e < phi:
        if gcd(e, phi) == 1:
            return e
        e += 1


# 7. Calculate d
def calculate_d(e, phi):
    return pow(e, -1, phi)


# 8. Generate keys
def generate_keys(p, q):
    n = p * q
    phi = calculate_phi(p, q)

    e = choose_e(phi)
    d = calculate_d(e, phi)

    public_key = (e, n)
    private_key = (d, n)

    return public_key, private_key


# 9. Encrypt message
def encrypt(message, public_key):
    e, n = public_key
    return [pow(ord(char), e, n) for char in message]


# 10. Decrypt message
def decrypt(ciphertext, private_key):
    d, n = private_key
    return "".join(
        chr(pow(number, d, n))
        for number in ciphertext
    )


# 11. Display results
def display_results(public_key, private_key, message):
    encrypted = encrypt(message, public_key)
    decrypted = decrypt(encrypted, private_key)

    print("Public Key :", public_key)
    print("Private Key:", private_key)
    print("Original   :", message)
    print("Encrypted  :", encrypted)
    print("Decrypted  :", decrypted)
    print("Successful :", decrypted == message)


# Program Execution
message = get_inputs()

p, q = generate_primes()

print("Generated p:", p)
print("Generated q:", q)

public_key, private_key = generate_keys(p, q)

display_results(public_key, private_key, message)
