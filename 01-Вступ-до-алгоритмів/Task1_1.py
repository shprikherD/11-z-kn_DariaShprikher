# Calculate the perimeter and area of a rectangle

a=float(input("Enter side a:"))
b=float(input("Enter side b:"))

if a>0 and b>0:
    P=2*(a+b)
    S=a*b
   
    print("Perimeter:",P)
    print("Area:",S)

else:
    print("Error: Sides must be positive numbers.")