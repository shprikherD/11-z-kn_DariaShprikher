# A string is given. Check whether it is a palindrome (ignoring case, spaces, and punctuation).

s = input("Enter a string: ")

t = "".join(ch.lower() for ch in s if ch.isalnum())

if t == t[::-1]:
    print("yes")
else:
    print("no")
