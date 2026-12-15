# power(a, n) — a^n for an integer n ≥ 0, without the ** operator. Implement the recursive version in O(log n).

def power_iter(a, n):
    """Return a raised to the non-negative integer power n."""
    result = 1

    while n > 0:
        if n % 2 == 1:
            result *= a

        a *= a
        n //= 2

    return result


def power_rec(a, n):
    """Return a raised to power n using fast recursion."""
    if n == 0:
        return 1

    if n % 2 == 0:
        half = power_rec(a, n // 2)
        return half * half

    return a * power_rec(a, n - 1)


assert power_iter(2, 10) == power_rec(2, 10) == 1024
assert power_iter(5, 0) == power_rec(5, 0) == 1
assert power_iter(3, 4) == power_rec(3, 4) == 81
assert power_iter(-2, 3) == power_rec(-2, 3) == -8

print("All tests passed")
