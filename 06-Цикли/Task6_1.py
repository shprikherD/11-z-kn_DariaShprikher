# A natural number n is given. Print the sum and the product of its digits.

n = int(input("Enter a natural number: "))

s, p = 0, 1
m = n

while m > 0:
    d = m % 10
    s += d
    p *= d
    m //= 10

print(f"sum = {s}, product = {p}")
