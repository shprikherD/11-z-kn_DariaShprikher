# A natural number n is given. Check whether the number is perfect (equal to the sum of its divisors other than itself).

n = int(input("Enter a natural number: "))

s = 0

for d in range(1, n // 2 + 1):
    if n % d == 0:
        s += d

if n == s:
    print("perfect")
else:
    print("not perfect")
