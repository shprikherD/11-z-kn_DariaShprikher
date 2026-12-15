# Determine the ECTS grade

s = int(input("Enter score: "))

if s < 0 or s > 100:
    print("error")
elif s >= 90:
    print("A")
elif s >= 82:
    print("B")
elif s >= 74:
    print("C")
elif s >= 64:
    print("D")
elif s >= 60:
    print("E")
elif s >= 35:
    print("FX")
else:
    print("F")
