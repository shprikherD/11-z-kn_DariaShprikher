# Three numbers are given. Print the largest of them.

a, b, c = map(float, input("Enter three numbers: ").split())

m = a

if b > m:
    m = b

if c > m:
    m = c

print(f"{m:g}")
