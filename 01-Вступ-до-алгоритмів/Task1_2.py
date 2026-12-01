# Calculate the circumference of a circle and the area of a disk

import math

r=float(input("Enter the radius of a circle:"))

C=2*math.pi*r
A=math.pi*r**2

print("Circumference:", round(C,4))
print("Area:", round(A,4))

