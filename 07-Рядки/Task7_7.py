# A string is given. Replace all digits with the # sign and print how many replacements were made.

import re

s = input("Enter a string: ")

res, k = re.subn(r"\d", "#", s)

print(f"{res}, replacements {k}")
