# Task1_1 - Compute the perimeter and area of a rectangle from its two sides.

### Given

a,b - sides of a rectangle (real numbers).

Constraints: a>0, b>0.

### Find

P - perimeter of the rectangle.

S - area of the rectangle.

### Model

P=2*(a+b)

S=a*b

### Algorithm

1. Input a.
2. Input b.
3. Compute P ← 2 * (a + b).
4. Compute S ← a * b.
5. Output P, S.
6. End.

### Tests

|Test|Input a|Input b|Expected P|Expected S|
|---|---|---|---|---|
|1|3|4|14|12|
|2|1|1|4|1|
|3|0.5|100|201|50|
|4(edge case)|0.01|2|4.02|0.02|
