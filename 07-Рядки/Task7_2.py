# A string is given. Count the number of vowels, consonants, and other characters (Latin letters)

s = input("Enter a string: ")

vowels = "aeiou"
v, c, o = 0, 0, 0

for ch in s.lower():
    if ch in vowels:
        v += 1
    elif "a" <= ch <= "z":
        c += 1
    else:
        o += 1

print(f"vowels {v}, consonants {c}, other {o}")
