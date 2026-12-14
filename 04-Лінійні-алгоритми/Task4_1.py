#A four-digit number is given. Print its digits in reverse order as a single number. 

n = int(input("Enter a four-digit number: "))

res = n % 10 * 1000 + n // 10 % 10 * 100 + n // 100 % 10 * 10 + n // 1000

print(res)
