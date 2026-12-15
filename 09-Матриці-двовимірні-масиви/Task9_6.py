# Count the positive, negative, and zero elements of the matrix.

m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

p, q, z = 0, 0, 0

for i in range(m):
    for j in range(n):
        if a[i][j] > 0:
            p += 1
        elif a[i][j] < 0:
            q += 1
        else:
            z += 1

print(f"positive {p}, negative {q}, zeros {z}")
