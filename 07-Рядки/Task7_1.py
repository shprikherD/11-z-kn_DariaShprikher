# A string is given. Print its length, its first and last characters, and the string in reverse order.

s = input("Enter a string: ")

print(f"Length: {len(s)}")

if s:
    print(f"First character: {s[0]}")
    print(f"Last character: {s[-1]}")
else:
    print("No characters")

print(f"Reversed: {s[::-1]}")
