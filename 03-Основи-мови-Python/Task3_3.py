# Read a three-digit number and print its digits separately, as well as the sum of the digits (use // and %).(473)


n = int(input("Enter a three-digit number: "))

a = n // 100
b = (n // 10) % 10
c = n % 10

s = a + b + c

print(f"Digits: {a}, {b}, {c}")
print(f"Sum: {s}")
