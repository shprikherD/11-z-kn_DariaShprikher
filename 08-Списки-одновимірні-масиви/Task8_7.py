# Remove all negative elements from the list and print how many elements were removed.

a = list(map(int, input("Enter integers: ").split()))

n = len(a)

a = [x for x in a if x >= 0]

k = n - len(a)

print(f"{a}, removed {k}") 
