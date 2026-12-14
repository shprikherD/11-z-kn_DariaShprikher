# A four-digit number is given. Perform a cyclic shift of its digits to the left (the first digit becomes the last). 

n = int(input("Enter a four-digit number: "))

res = n % 1000 * 10 + n // 1000

print(res)
