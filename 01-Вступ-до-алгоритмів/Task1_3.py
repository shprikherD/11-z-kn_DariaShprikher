# Compute the volume and total surface area of a rectangular cuboid from its three dimensions.

a=float(input("Enter side a:"))
b=float(input("Enter side b:"))
c=float(input("Enter side c:"))

if a>0 and b>0 and c>0:
    V=a*b*c
    S=2*(a*b+a*c+b*c)
    print("Surface area:",S)
    print("Volume:",V)
else:
    print("Error: Sides must be positive numbers.")
    