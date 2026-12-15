# Print the list in reverse order without using the slice [::-1] or the reverse() method.

a = list(map(int, input("Enter integers: ").split()))

res = []

for i in range(len(a) - 1, -1, -1):
    res.append(a[i])

print(res)
