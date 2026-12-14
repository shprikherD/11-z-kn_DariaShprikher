# Read a deposit amount and the annual rate (%) and print the amount after 3 years with compound interest. (1000 10)


p, r = map(float, input("Enter deposit and annual rate: ").split())

a = p * (1 + r / 100) ** 3

print(f"Amount after 3 years: {a:.2f}")
