x, y = map(float, input("Enter x and y: ").split())

if x == 0 and y == 0:
    print("origin")
elif x == 0:
    print("on the OY axis")
elif y == 0:
    print("on the OX axis")
elif x > 0 and y > 0:
    print("I")
elif x < 0 and y > 0:
    print("II")
elif x < 0 and y < 0:
    print("III")
else:
    print("IV")
