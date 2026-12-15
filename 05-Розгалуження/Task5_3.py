# Determine whether a year is a leap year

y = int(input("Enter a year: "))

if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
    print("yes")
else:
    print("no")
