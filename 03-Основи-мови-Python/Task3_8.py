# Read a person's mass (kg) and height (m) and print the body mass index BMI = m / h². (70 1.75)

m, h = map(float, input("Enter mass and height: ").split())

bmi = m / h ** 2

print(f"BMI = {bmi:.2f}")