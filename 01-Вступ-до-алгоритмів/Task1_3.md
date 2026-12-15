# Task1_3 - Compute the volume and total surface area of a rectangular cuboid from its three dimensions.

### Given

a,b,c - sides of a rectangular cuboid.

Constraints: a>0, b>0, c>0.

### Find

V - volume of rectangular cuboid

S - total surface area of rectangular cuboid

### Model 

V=a*b*c

S=2*(a*b+a*c+b*c)

### Algorithm

1. Input a.
2. Input b.
3. Input c.
4. Compute V ← a * b * c.
5. Compute S ← 2 * (a * b + a * c + b * c).
6. Output V, S.
7. End.

### Tests

|Test|Input a|Input b|Input c|Expected V|Expected S|
|---|---|---|---|---|---|
|1|2|3|4|24|52|
|2|1|1|1|1|6|
|3 (edge case)|0.01|2|2|0.04|8.08|
