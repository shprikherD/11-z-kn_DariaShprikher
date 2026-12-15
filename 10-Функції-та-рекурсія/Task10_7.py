# reverse_number(n) — the number written with its digits in reverse order.

def reverse_number_iter(n):
    """Return the digits of a non-negative integer n in reverse order."""
    res = 0

    while n > 0:
        res = res * 10 + n % 10
        n //= 10

    return res


def reverse_number_rec(n, res=0):
    """Reverse the digits of n recursively using accumulator res."""
    if n == 0:
        return res

    return reverse_number_rec(n // 10, res * 10 + n % 10)


assert reverse_number_iter(12345) == reverse_number_rec(12345) == 54321
assert reverse_number_iter(7) == reverse_number_rec(7) == 7
assert reverse_number_iter(1200) == reverse_number_rec(1200) == 21
assert reverse_number_iter(0) == reverse_number_rec(0) == 0

print("All tests passed")
