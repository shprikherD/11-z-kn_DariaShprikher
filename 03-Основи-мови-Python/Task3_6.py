# Read the two legs of a right triangle and print the hypotenuse, the perimeter, and the area. (3 4)

import math

a = float(input("Enter a: "))
b = float(input("Enter b: "))

c = math.hypot(a, b)

print(f"Hypotenuse: {c:.2f}")
print(f"Perimeter: {a + b + c:.2f}")
print(f"Area: {a * b / 2:.2f}")
