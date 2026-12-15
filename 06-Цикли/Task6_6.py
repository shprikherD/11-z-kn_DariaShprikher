# A natural number n is given. Determine whether it is prime (check divisors only up to √n).

n = int(input("Enter a natural number: "))

if n < 2:
    print("neither prime nor composite")
else:
    prime = True
    d = 2

    while d * d <= n:
        if n % d == 0:
            prime = False
            break

        d += 1

    if prime:
        print("prime")
    else:
        print("composite")
