# A string of words is given. Print each word capitalized, as well as the abbreviation made of the first letters.

s = input("Enter a string: ")

words = s.split()

res = " ".join(word.capitalize() for word in words)
abbr = "".join(word[0].upper() for word in words)

print(f"{res}, {abbr}")
