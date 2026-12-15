# Perform a cyclic shift of the elements to the left by k positions.

a = list(map(int, input("Enter integers: ").split()))
k = int(input("Enter k: "))

if a:
    k = k % len(a)
    a = a[k:] + a[:k]

print(a)
