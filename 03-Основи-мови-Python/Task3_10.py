# Read the number of minutes of a call, the price per minute, and the VAT (%), and print the amount without VAT, the VAT amount, and the total due.

minutes, price, vat = map(float, input("Enter minutes, price per minute and VAT: ").split())

without_vat = minutes * price
vat_amount = without_vat * vat / 100
total = without_vat + vat_amount

print(f"without VAT: {without_vat:.2f}")
print(f"VAT:         {vat_amount:.2f}")
print(f"total:       {total:.2f}")
