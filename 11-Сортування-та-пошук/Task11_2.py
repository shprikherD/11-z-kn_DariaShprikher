# Implement insertion sort. Compare the number of operations on sets A, B, C — explain the difference.

def insertion_sort(a):
    """Sort list a by insertion and return comparisons and shifts."""
    comparisons = 0
    shifts = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0:
            comparisons += 1

            if a[j] <= key:
                break

            a[j + 1] = a[j]
            shifts += 1
            j -= 1

        a[j + 1] = key

    return a, comparisons, shifts


tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7]
}

for name, a in tests.items():
    res, comparisons, shifts = insertion_sort(a.copy())
    print(f"{name}: {res}, comparisons = {comparisons}, shifts = {shifts}")

# Set A requires comparisons and shifts because it is unsorted.
# Set B is already sorted, so no shifts are needed.
# Set C is in reverse order, so it requires the maximum
# number of shifts for a list of five elements.
