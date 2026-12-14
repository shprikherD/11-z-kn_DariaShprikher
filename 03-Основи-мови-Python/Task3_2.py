# Read an integer (a number of seconds) and print it in the format hours:minutes:seconds. (3725s) 


n = int(input("Enter seconds: "))

s = n % 60
m = n // 60
h = m // 60
m = m % 60

print(f"{h}:{m:02d}:{s:02d}")
