# A three-digit number is given. Swap its first and last digits. 

n = int(input("Enter a three-digit number: "))

res = n % 10 * 100 + n // 10 % 10 * 10 + n // 100

print(res)
