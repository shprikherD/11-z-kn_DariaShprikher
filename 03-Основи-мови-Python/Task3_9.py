# Read two integers and print their GCD and LCM (use math.gcd; LCM = a*b // GCD).

import math

a, b = map(int, input("Enter two integers: ").split())

gcd = math.gcd(a, b)
lcm = abs(a * b) // (gcd or 1)

print(f"GCD = {gcd}, LCM = {lcm}")
