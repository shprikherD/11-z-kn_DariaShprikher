# Solve a quadratic equation

import math

a, b, c = map(float, input("Enter a, b, c: ").split())

EPS = 1e-9

if a == 0:
    if b == 0:
        if c == 0:
            print("infinitely many solutions")
        else:
            print("no roots")
    else:
        x = -c / b
        print(f"linear: x={x:g}")
else:
    D = b ** 2 - 4 * a * c

    if abs(D) < EPS:
        x = -b / (2 * a)
        print(f"x={x:g}")
    elif D > 0:
        x1 = (-b + math.sqrt(D)) / (2 * a)
        x2 = (-b - math.sqrt(D)) / (2 * a)
        print(f"x1={x1:g}, x2={x2:g}")
    else:
        print("no roots")
