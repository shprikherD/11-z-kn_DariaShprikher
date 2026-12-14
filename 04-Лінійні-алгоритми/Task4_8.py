# A number of centimeters is given. Print how many meters and centimeters that is, and how many full inches (1 inch = 2.54 cm).

n = int(input("Enter centimeters: "))

m = n // 100
cm = n % 100
inches = n * 100 // 254

print(f"{m} m {cm} cm")
print(f"Full inches: {inches}")
