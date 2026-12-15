# The weight of luggage (kg) and the ticket class (econom / business) are given. Free allowance: econom — 20 kg, business — 30 kg. Each kilogram over the allowance costs 15 UAH. Print the surcharge.

w, ticket = input("Enter weight and ticket class: ").split()
w = float(w)

if w < 0:
    print("error")
elif ticket == "econom":
    if w > 20:
        print(f"{(w - 20) * 15:g}")
    else:
        print("0")
elif ticket == "business":
    if w > 30:
        print(f"{(w - 30) * 15:g}")
    else:
        print("0")
else:
    print("error")
