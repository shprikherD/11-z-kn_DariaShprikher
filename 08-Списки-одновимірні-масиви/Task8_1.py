# Print the sum, product, number of elements, and arithmetic mean of the list.

a = list(map(int, input("Enter integers: ").split()))

s = sum(a)
p = 1
n = len(a)

for x in a:
    p *= x

print(f"sum {s}, product {p}, n={n}")

if n > 0:
    print(f"mean {s / n:.2f}")
else:
    print("mean undefined")
