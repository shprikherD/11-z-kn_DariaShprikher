# Read the coordinates of two points and print the distance between them (use math.hypot). (0 0 3 4)

import math

x1, y1, x2, y2 = map(int, input("Enter coordinates: ").split())

d = math.hypot(x2 - x1, y2 - y1)

print(f"d = {d:.2f}")
