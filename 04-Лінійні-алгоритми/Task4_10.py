# A six-digit number is given — a date in the format DDMMYY. Print it as DD.MM.20YY.

n = int(input("Enter a date (DDMMYY): "))

day = n // 10000
month = n // 100 % 100
year = n % 100

print(f"{day:02d}.{month:02d}.20{year:02d}")
