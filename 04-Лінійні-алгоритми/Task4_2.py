# A five-digit number is given. Print the sum and the product of its digits.

n = int(input("Enter a five-digit number: "))

a = n // 10000
b = n // 1000 % 10
c = n // 100 % 10
d = n // 10 % 10
e = n % 10

s = a + b + c + d + e
p = a * b * c * d * e

print(f"Sum: {s}")
print(f"Product: {p}")
