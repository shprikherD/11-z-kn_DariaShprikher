# Determine the type of triangle

a, b, c = map(float, input("Enter three segment lengths: ").split())

if a <= 0 or b <= 0 or c <= 0:
    print("not a triangle")
elif a + b <= c or a + c <= b or b + c <= a:
    print("not a triangle")
elif a == b == c:
    print("equilateral")
elif a == b or a == c or b == c:
    print("isosceles")
else:
    print("scalene")
