# A string and a character are given. Count how many times the character occurs and print the indices of all its occurrences.

s = input("Enter a string: ")
ch = input("Enter a character: ")

k = 0
indices = []

for i, c in enumerate(s):
    if c == ch:
        k += 1
        indices.append(str(i))

print(f"{k} times")
print(f"indices: {' '.join(indices)}")
