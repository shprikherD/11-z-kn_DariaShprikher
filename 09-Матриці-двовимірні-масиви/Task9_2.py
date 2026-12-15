# Print the sum of the elements of each row and of each column.

m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

rows = []
columns = []

for i in range(m):
    rows.append(sum(a[i]))

for j in range(n):
    columns.append(sum(a[i][j] for i in range(m)))

print("rows:", *rows)
print("columns:", *columns)
