# A natural number n is given. Compute n! and the sum 1! + 2! + … + n!. 

n = int(input("Enter a natural number: "))

p, s = 1, 0

for i in range(1, n + 1):
    p *= i
    s += p

print(f"{n}! = {p}, sum = {s}")
