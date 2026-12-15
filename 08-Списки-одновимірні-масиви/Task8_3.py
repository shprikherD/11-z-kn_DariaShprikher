# Count the positive, negative, and zero elements.

a = list(map(int, input("Enter integers: ").split()))

p = sum(1 for x in a if x > 0)
n = sum(1 for x in a if x < 0)
z = sum(1 for x in a if x == 0)

print(f"positive {p}, negative {n}, zeros {z}")
