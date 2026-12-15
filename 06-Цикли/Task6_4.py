# A natural number n is given. Print the number written with the same digits in reverse order (without using strings).

n = int(input("Enter a natural number: "))

res = 0
m = n

while m > 0:
    d = m % 10
    res = res * 10 + d
    m //= 10

print(res)
