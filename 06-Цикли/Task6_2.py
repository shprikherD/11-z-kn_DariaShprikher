# Number of digits and even digits. Print the number of digits and the number of even digits.

n = int(input("Enter a natural number: "))

k, e = 0, 0
m = n

while m > 0:
    d = m % 10
    k += 1

    if d % 2 == 0:
        e += 1

    m //= 10

print(f"digits = {k}, even = {e}")
