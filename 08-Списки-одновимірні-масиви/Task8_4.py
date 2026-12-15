# Print the sum of the elements at even indices and the sum of the elements at odd indices.

a = list(map(int, input("Enter integers: ").split()))

e, o = 0, 0

for i, x in enumerate(a):
    if i % 2 == 0:
        e += x
    else:
        o += x

print(f"even indices {e}, odd {o}")
