# Sort the rows of the matrix in ascending order of the sum of their elements.

m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

a.sort(key=sum)

for row in a:
    print(" ".join(f"{x:4d}" for x in row))
