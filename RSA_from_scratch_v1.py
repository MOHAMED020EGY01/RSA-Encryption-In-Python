import sys
# 1. Validate prime number
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


# 2. Receive p, q and message from terminal
def get_inputs():
    if len(sys.argv) != 4:
        print('Usage: py RSA_from_scratch_v1.py p q "message"')
        sys.exit()

    try:
        p = int(sys.argv[1])
        q = int(sys.argv[2])
    except ValueError:
        print("Error: p and q must be integers.")
        sys.exit()

    message = sys.argv[3]

    if not is_prime(p) or not is_prime(q):
        print("Error: p and q must be prime.")
        sys.exit()

    if p == q:
        print("Error: p and q must be different.")
        sys.exit()

    if p * q <= 127:
        print("Error: p * q must be greater than 127.")
        sys.exit()

    return p, q, message


# 3. Calculate GCD
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# 4. Calculate Phi
def calculate_phi(p, q):
    return (p - 1) * (q - 1)


# 5. Choose e
def choose_e(phi):
    e = 2
    while e < phi:
        if gcd(e, phi) == 1:
            return e
        e += 1


# 6. Calculate d
def calculate_d(e, phi):
    return pow(e, -1, phi)


# 7. Generate keys
def generate_keys(p, q):
    n = p * q
    phi = calculate_phi(p, q)

    e = choose_e(phi)
    d = calculate_d(e, phi)

    public_key = (e, n)
    private_key = (d, n)

    return public_key, private_key


# 8. Encrypt message
def encrypt(message, public_key):
    e, n = public_key
    return [pow(ord(char), e, n) for char in message]


# 9. Decrypt message
def decrypt(ciphertext, private_key):
    d, n = private_key
    return "".join(
        chr(pow(number, d, n))
        for number in ciphertext
    )


# 10. Display results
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
p, q, message = get_inputs()

public_key, private_key = generate_keys(p, q)

display_results(public_key, private_key, message)
