# A number of days is given. Print how many full weeks and days that is.

n = int(input("Enter days: "))

w = n // 7
d = n % 7

print(f"Weeks: {w}, Days: {d}")
