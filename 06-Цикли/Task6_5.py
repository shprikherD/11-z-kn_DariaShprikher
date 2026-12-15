# A natural number n is given. Print all its divisors and their count.

n = int(input("Enter a natural number: "))

k = 0

for d in range(1, n + 1):
    if n % d == 0:
        print(d, end=" ")
        k += 1

print(f"({k} divisors)")
