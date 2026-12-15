# A natural number n is given. Print the first n Fibonacci numbers and their sum.

n = int(input("Enter a natural number: "))

a, b = 0, 1
s = 0

for i in range(n):
    if i > 0:
        print(" ", end="")

    print(a, end="")
    s += a
    a, b = b, a + b

print(f", sum = {s}")
