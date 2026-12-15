# factorial(n) — compute n! for an integer n ≥ 0.

def factorial_iter(n):
    """Return the factorial of a non-negative integer n."""
    p = 1

    for i in range(1, n + 1):
        p *= i

    return p


def factorial_rec(n):
    """Return the factorial of a non-negative integer n recursively."""
    if n <= 1:
        return 1

    return n * factorial_rec(n - 1)


assert factorial_iter(0) == factorial_rec(0) == 1
assert factorial_iter(1) == factorial_rec(1) == 1
assert factorial_iter(5) == factorial_rec(5) == 120
assert factorial_iter(10) == factorial_rec(10) == 3628800

print("All tests passed")
