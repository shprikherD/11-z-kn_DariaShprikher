# Implement binary search iteratively. Print the sequence of checked mid indices.

def binary_search(a, target):
    """Return target index, comparison count and checked mid indices."""
    lo, hi = 0, len(a) - 1
    comparisons = 0
    mids = []

    while lo <= hi:
        mid = (lo + hi) // 2
        mids.append(mid)

        comparisons += 1

        if a[mid] == target:
            return mid, comparisons, mids

        comparisons += 1

        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1, comparisons, mids


tests = {
    "A": [1, 2, 5, 5, 6, 9],
    "B": [1, 2, 3, 4, 5],
    "C": [1, 2, 3, 4, 5],
    "D": [],
    "E": [7],
    "F": [1, 3, 5, 7, 9, 11]
}

for name, a in tests.items():
    for target in [9, 100, 5, 7]:
        index, comparisons, mids = binary_search(a, target)
        print(f"{name}, target={target}: mid: {mids}, index {index}, comparisons = {comparisons}")

assert binary_search(tests["F"], 9) == (4, 3, [2, 4])
