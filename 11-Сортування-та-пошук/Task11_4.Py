# Implement merge sort (recursively). Print the recursion depth for set A.

def merge_sort(a):
    """Sort list a and return comparisons, swaps and recursion depth."""
    if len(a) <= 1:
        return a, 0, 0, 1

    mid = len(a) // 2

    x, c1, s1, d1 = merge_sort(a[:mid])
    y, c2, s2, d2 = merge_sort(a[mid:])

    res = []
    i, j = 0, 0
    comparisons = 0

    while i < len(x) and j < len(y):
        comparisons += 1

        if x[i] <= y[j]:
            res.append(x[i])
            i += 1
        else:
            res.append(y[j])
            j += 1

    res += x[i:] + y[j:]

    return res, comparisons + c1 + c2, 0, 1 + max(d1, d2)


tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7]
}

for name, a in tests.items():
    res, comparisons, swaps, depth = merge_sort(a.copy())
    print(f"{name}: {res}, comparisons = {comparisons}, swaps = {swaps}, depth = {depth}")
