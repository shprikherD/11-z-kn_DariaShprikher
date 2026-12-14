# Compute n! (factorial). Trace for n = 5.

n=int(input("Enter n:"))

f=1
i=1

while i<= n:
    f=f*i
    i=i+1

print("Factorial:", f)
