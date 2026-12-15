# digit_count(n) — the number of digits of a natural number.

def digit_count_iter(n):
    """Return the number of digits of a non-negative integer n."""
    k = 1

    while n >= 10:
        k += 1
        n //= 10

    return k


def digit_count_rec(n):
    """Return the number of digits of n recursively."""
    if n < 10:
        return 1

    return 1 + digit_count_rec(n // 10)


assert digit_count_iter(0) == digit_count_rec(0) == 1
assert digit_count_iter(7) == digit_count_rec(7) == 1
assert digit_count_iter(70500) == digit_count_rec(70500) == 5
assert digit_count_iter(10) == digit_count_rec(10) == 2

print("All tests passed")
