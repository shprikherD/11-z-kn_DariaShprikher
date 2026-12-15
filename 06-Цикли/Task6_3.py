# A natural number n is given. Print its largest and smallest digits.

n = int(input("Enter a natural number: "))

mx = mn = n % 10
m = n

while m > 0:
    d = m % 10

    if d > mx:
        mx = d

    if d < mn:
        mn = d

    m //= 10

print(f"max = {mx}, min = {mn}")
