# digit_sum(n) — the sum of the digits of a natural number.

def digit_sum_iter(n):
    """Return the sum of the digits of a non-negative integer n."""
    s = 0

    while n > 0:
        s += n % 10
        n //= 10

    return s


def digit_sum_rec(n):
    """Return the sum of the digits of n recursively."""
    if n < 10:
        return n

    return n % 10 + digit_sum_rec(n // 10)


assert digit_sum_iter(0) == digit_sum_rec(0) == 0
assert digit_sum_iter(7) == digit_sum_rec(7) == 7
assert digit_sum_iter(12345) == digit_sum_rec(12345) == 15
assert digit_sum_iter(70500) == digit_sum_rec(70500) == 12

print("All tests passed")
