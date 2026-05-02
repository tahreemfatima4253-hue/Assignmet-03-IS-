import hashlib
# --- Task 1: Simple RSA Implementation ---
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
def mod_inverse(e, phi):
    d = 0
    x1, x2 = 0, 1
    y1, y2 = 1, 0
    temp_phi = phi
    while e > 0:
        temp1 = temp_phi // e
        temp2 = temp_phi - temp1 * e
        temp_phi = e
        e = temp2
        x = x2 - temp1 * x1
        y = y2 - temp1 * y1
        x2, x1 = x1, x
        y2, y1 = y1, y
    if temp_phi == 1:
        return y2 % phi


def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    if gcd(e, phi) != 1:
        e = 3
        while gcd(e, phi) != 1:
            e += 2
    d = mod_inverse(e, phi)
    return ((e, n), (d, n))


def encrypt(pk, plaintext):
    e, n = pk
    return [pow(ord(char), e, n) for char in plaintext]


def decrypt(pk, ciphertext):
    d, n = pk
    return ''.join([chr(pow(char, d, n)) for char in ciphertext])

