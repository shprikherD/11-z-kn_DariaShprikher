# Implement sorting in descending order and sorting by a key (by the absolute value of the number) — based on any of the previous algorithms.

def custom_sort(a, key=lambda x: x, descending=False):
    """Sort list a by a key and return comparisons and swaps."""
    comparisons = 0
    swaps = 0

    for i in range(len(a) - 1):
        mi = i

        for j in range(i + 1, len(a)):
            comparisons += 1

            if descending:
                if key(a[j]) > key(a[mi]):
                    mi = j
            else:
                if key(a[j]) < key(a[mi]):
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
    "E": [7],
    "F": [-5, 2, -1, 3]
}

for name, a in tests.items():
    print(f"Set {name}: {a}")

    res, comparisons, swaps = custom_sort(a.copy(), descending=True)
    print(f"Descending: {res}, comparisons = {comparisons}, swaps = {swaps}")

    res, comparisons, swaps = custom_sort(a.copy(), key=abs)
    print(f"By absolute value: {res}, comparisons = {comparisons}, swaps = {swaps}")

assert custom_sort([-5, 2, -1, 3], key=abs)[0] == [-1, 2, 3, -5]
