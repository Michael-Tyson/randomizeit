import secrets
import math

def is_prime(n, k=40):
    if n < 2:
        return False

    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False

    d = n - 1
    s = 0

    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(k):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False

    return True


def generate_prime(bits):
    while True:
        n = secrets.randbits(bits)
        n |= (1 << (bits - 1)) | 1

        if is_prime(n):
            return n


def generate_rsa_keys(bits=2048):
    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)

    while p == q:
        q = generate_prime(bits // 2)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537
    d = pow(e, -1, phi)

    public_key = (n,e)
    private_key = d

    return public_key, private_key


public, private = generate_rsa_keys()
text="helloworld"
plaintext=text.encode("utf-8")
m = int.from_bytes(plaintext, byteorder="big")
cipher=pow(m,65537,public[0])
plaintext=pow(cipher,private,public[0])
plaintext= plaintext.to_bytes((plaintext.bit_length() + 7) // 8, "big")
text=plaintext.decode("utf-8")
print("Public Key:", public)
print("Private Key:", private)
print("cipher",cipher)
print("plaintext",text)