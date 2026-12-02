# Compute the amount of a deposit after one year with simple interest: the initial amount and the annual rate in percent are given.

P=float(input("Enter initial deposit amount:"))
r=float(input("Enter annual rate (%):"))

if P>0 and r>=0:
    A=P*(1+r/100)
    print("Deposit amount after one year:", round(A,2))
else:
    print("Error: deposit amount must be positive and interest rate cannot be negative.")
