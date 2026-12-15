# A string of words separated by spaces is given. Print the number of words and the longest word.

s = input("Enter a string: ")

words = s.split()

print(f"Words: {len(words)}")

if words:
    longest = max(words, key=len)
    print(f"Longest: {longest}")
else:
    print("No words")
