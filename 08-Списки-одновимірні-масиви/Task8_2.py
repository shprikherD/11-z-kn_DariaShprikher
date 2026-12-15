# Print the maximum and minimum elements and their indices.

a = list(map(int, input("Enter integers: ").split()))

if a:
    mx = max(a)
    mn = min(a)

    print(f"max={mx} (index {a.index(mx)})")
    print(f"min={mn} (index {a.index(mn)})")
else:
    print("Empty list")
