# A two-digit number is given. Print the number made of the same digits written in reverse order, and the sum of both numbers.

n = int(input("Enter a two-digit number: "))

a = n // 10
b = n % 10

res = b * 10 + a
s = n + res

print(f"{res}, sum = {s}")
