# Print the sum of all elements, the maximum and the minimum with their positions.

m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

s = 0
mx, mi, mj = a[0][0], 0, 0
mn, ni, nj = a[0][0], 0, 0

for i in range(m):
    for j in range(n):
        s += a[i][j]

        if a[i][j] > mx:
            mx, mi, mj = a[i][j], i, j

        if a[i][j] < mn:
            mn, ni, nj = a[i][j], i, j

print(f"max={mx} ({mi},{mj}), min={mn} ({ni},{nj}), sum={s}")
