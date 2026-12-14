# A number of minutes is given. Print how many full days, hours, and minutes that is.   

n = int(input("Enter minutes: "))

m = n % 60
h = n // 60 % 24
d = n // 60 // 24

print(f"Days: {d}, Hours: {h}, Minutes: {m}")
