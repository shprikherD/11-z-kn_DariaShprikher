# Read the radius of a circle and print the circumference and the area of the disk. (2.5)

import math

r = float(input("Enter radius: "))

print(f"Circumference: {2 * math.pi * r:.2f}")
print(f"Area: {math.pi * r ** 2:.2f}")

