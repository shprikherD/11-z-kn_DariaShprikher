# Implement linear search that returns the index of the first occurrence or −1. Count the number of comparisons.

def linear_search(a, target):
    """Return the first index of target or -1 and comparison count."""
    comparisons = 0

    for i, x in enumerate(a):
        comparisons += 1

        if x == target:
            return i, comparisons

    return -1, comparisons


tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7]
}

for name, a in tests.items():
    for target in [9, 100, 5, 7]:
        index, comparisons = linear_search(a, target)
        print(f"{name}, target={target}: index {index}, comparisons = {comparisons}")

assert linear_search(tests["A"], 9) == (2, 3)
assert linear_search(tests["A"], 100) == (-1, 6)
assert linear_search(tests["A"], 5) == (0, 1)
