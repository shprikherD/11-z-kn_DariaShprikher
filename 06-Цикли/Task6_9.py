# A natural number n is given. Print all prime numbers from 2 to n and their count.

n = int(input("Enter a natural number: "))

k = 0

for i in range(2, n + 1):
    prime = True
    d = 2

    while d * d <= i:
        if i % d == 0:
            prime = False
            break

        d += 1

    if prime:
        print(i, end=" ")
        k += 1

print(f"({k} numbers)")
