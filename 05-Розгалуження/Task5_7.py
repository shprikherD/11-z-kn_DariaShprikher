# Determine the seasone

m = int(input("Enter month number: "))

if m == 12 or m == 1 or m == 2:
    print("winter")
elif 3 <= m <= 5:
    print("spring")
elif 6 <= m <= 8:
    print("summer")
elif 9 <= m <= 11:
    print("autumn")
else:
    print("error")
