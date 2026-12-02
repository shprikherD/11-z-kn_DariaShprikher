# Calculate the circumference of a circle and the area of a disk

import math

r=float(input("Enter the radius of a circle:"))

if r>0:
    C=2*math.pi*r
    S=math.pi*r**2
    
    print("Circumference:", round(C,4))
    print("Area:", round(S,4))
else:
    print("Error: radius must be positive number.")
