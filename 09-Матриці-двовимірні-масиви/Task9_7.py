# Swap two specified rows of the matrix, then two columns.

m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

r1, r2 = map(int, input().split())
c1, c2 = map(int, input().split())

if 0 <= r1 < m and 0 <= r2 < m and 0 <= c1 < n and 0 <= c2 < n:
    a[r1], a[r2] = a[r2], a[r1]

    for i in range(m):
        a[i][c1], a[i][c2] = a[i][c2], a[i][c1]

    for row in a:
        print(" ".join(f"{x:4d}" for x in row))
else:
    print("error")
