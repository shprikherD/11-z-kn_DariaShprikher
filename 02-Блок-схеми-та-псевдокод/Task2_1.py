# Find the maximum of three numbers. Trace for (5, 9, 2).

a=int(input("Enter a: "))
b=int(input("Enter b: "))
c=int(input("Enter c: "))

m=a

if b>m:
    m=b

if c>m:
    m=c

print("Maximum:", m)

