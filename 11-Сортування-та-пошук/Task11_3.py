# Implement bubble sort with early termination. Show that on set B only one pass is performed.

def bubble_sort(a):
    """Sort list a and return comparisons, swaps and passes."""
    n = len(a)
    comparisons = 0
    swaps = 0
    passes = 0

    for i in range(n - 1):
        swapped = False
        passes += 1

        for j in range(n - 1 - i):
            comparisons += 1

            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True

        if not swapped:
            break

    return a, comparisons, swaps, passes


tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7]
}

for name, a in tests.items():
    res, comparisons, swaps, passes = bubble_sort(a.copy())
    print(f"{name}: {res}, comparisons = {comparisons}, swaps = {swaps}, passes = {passes}")

assert bubble_sort(tests["B"].copy())[3] == 1
