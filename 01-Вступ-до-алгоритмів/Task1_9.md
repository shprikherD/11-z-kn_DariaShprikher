# Task1_9 - Compute the area of a triangle from its three sides (Heron's formula).

### Given

a, b, c - sides of the triangle.

Constraints:

a > 0, b > 0, c > 0

a+b > c

a+c > b

b+c > a

### Find

S - area of the triangle.

### Model

p=(a+b+c)/2

S=√(p*(p-a)*(p-b)*(p-c))

### Algorithm

1. Input a.
2. Input b.
3. Input c.
4. Compute p ← (a+b+c)/2.
5. Compute S ← √(p*(p-a)*(p-b)*(p-c)).
6. Output S.
7. End.

### Test

|Test|Input a|Input b|Input c|Expected S|
|---|---|---|---|---|
|1|3|4|5|6|
|2|5|5|6|12|
|3|1|1|1.99|≈0.09938|
