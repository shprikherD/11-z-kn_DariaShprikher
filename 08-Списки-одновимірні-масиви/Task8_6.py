# Swap the first and last elements, the second and second-to-last, and so on (reverse in place) — show the result and confirm that no new list was created.

a = list(map(int, input("Enter integers: ").split()))

b = a

for i in range(len(a) // 2):
    a[i], a[-1 - i] = a[-1 - i], a[i]

print(a)
print(f"Same list: {a is b}")
