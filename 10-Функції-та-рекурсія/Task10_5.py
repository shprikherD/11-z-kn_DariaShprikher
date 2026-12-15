# gcd(a, b) — the greatest common divisor (Euclid's algorithm).

def gcd_iter(a, b):
    """Return the greatest common divisor of integers a and b."""
    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return a


def gcd_rec(a, b):
    """Return the greatest common divisor of a and b recursively."""
    if b == 0:
        return abs(a)

    return gcd_rec(b, a % b)


assert gcd_iter(48, 18) == gcd_rec(48, 18) == 6
assert gcd_iter(17, 5) == gcd_rec(17, 5) == 1
assert gcd_iter(12, 0) == gcd_rec(12, 0) == 12
assert gcd_iter(0, 0) == gcd_rec(0, 0) == 0

print("All tests passed")
