# Compute the sum of the elements of the main and secondary diagonals (for a square matrix).

m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

main_diag = sum(a[i][i] for i in range(n))
anti_diag = sum(a[i][n - 1 - i] for i in range(n))

print(f"main = {main_diag}, secondary = {anti_diag}")
