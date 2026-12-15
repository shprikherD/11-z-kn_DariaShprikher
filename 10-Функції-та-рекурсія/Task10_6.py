# fib(n) — the n-th Fibonacci number (fib(0)=0, fib(1)=1). The recursive version uses memoization; compare the running time of the naive and the memoized versions for n = 35.

from functools import lru_cache
from time import perf_counter


def fib_iter(n):
    """Return the n-th Fibonacci number for a non-negative integer n."""
    a, b = 0, 1

    for _ in range(n):
        a, b = b, a + b

    return a


def fib_naive(n):
    """Return the n-th Fibonacci number using naive recursion."""
    if n < 2:
        return n

    return fib_naive(n - 1) + fib_naive(n - 2)


@lru_cache(maxsize=None)
def fib_rec(n):
    """Return the n-th Fibonacci number using memoized recursion."""
    if n < 2:
        return n

    return fib_rec(n - 1) + fib_rec(n - 2)


assert fib_iter(0) == fib_rec(0) == 0
assert fib_iter(1) == fib_rec(1) == 1
assert fib_iter(10) == fib_rec(10) == 55
assert fib_iter(30) == fib_rec(30) == 832040

start = perf_counter()
result_naive = fib_naive(35)
time_naive = perf_counter() - start

fib_rec.cache_clear()

start = perf_counter()
result_rec = fib_rec(35)
time_rec = perf_counter() - start

assert result_naive == result_rec == fib_iter(35) == 9227465

print("All tests passed")
print(f"fib(35) = {result_rec}")
print(f"Naive recursion: {time_naive:.6f} seconds")
print(f"Memoized recursion: {time_rec:.6f} seconds")
