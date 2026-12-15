# Implement quicksort. Show a set on which the chosen pivot gives the worst case.

def quick_sort(a):
    """Sort list a and return comparisons, swaps and recursion depth."""
    if len(a) <= 1:
        return a, 0, 0, 1

    pivot = a[len(a) // 2]

    less = []
    equal = []
    greater = []
    comparisons = 0

    for x in a:
        comparisons += 1

        if x < pivot:
            less.append(x)
        else:
            comparisons += 1

            if x == pivot:
                equal.append(x)
            else:
                greater.append(x)

    left, c1, s1, d1 = quick_sort(less)
    right, c2, s2, d2 = quick_sort(greater)

    return left + equal + right, comparisons + c1 + c2, 0, 1 + max(d1, d2)


tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7],
    "Worst": [6, 4, 2, 1, 3, 5]
}

for name, a in tests.items():
    res, comparisons, swaps, depth = quick_sort(a.copy())
    print(f"{name}: {res}, comparisons = {comparisons}, swaps = {swaps}, depth = {depth}")

# The worst case occurs when the middle element is always
# the smallest element of the current list.
# The partitions are unbalanced, so the complexity is O(n^2).
