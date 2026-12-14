# Compute the sum of the digits of a natural number. Trace for 1234.

n=int(input("Enter a natural number: "))

s=0

while n>0:
    d=n%10
    s=s+d
    n=n//10

print("Sum of digits:", s)
