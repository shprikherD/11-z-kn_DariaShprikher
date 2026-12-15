# A string is given. Print it with the extra spaces removed (at the beginning, at the end, and doubled ones inside).

s = input("Enter a string: ")

res = " ".join(s.split())

print(res)
