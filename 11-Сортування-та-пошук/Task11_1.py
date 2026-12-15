# Implement selection sort. Print the number of comparisons and swaps for each test set.

def selection_sort(a):
    """Sort list a by selection and return the result and operation counts."""
    n = len(a)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        mi = i

        for j in range(i + 1, n):
            comparisons += 1

            if a[j] < a[mi]:
                mi = j

        if mi != i:
            a[i], a[mi] = a[mi], a[i]
            swaps += 1

    return a, comparisons, swaps


tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7]
}

for name, a in tests.items():
    res, comparisons, swaps = selection_sort(a.copy())
    print(f"{name}: {res}, comparisons = {comparisons}, swaps = {swaps}")
