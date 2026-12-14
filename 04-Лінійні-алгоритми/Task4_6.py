# An amount in kopiykas is given. Print it as "X UAH Y kop" (the kopiykas as two digits).

n = int(input("Enter amount in kopiykas: "))

h = n // 100
k = n % 100

print(f"{h} UAH {k:02d} kop")
