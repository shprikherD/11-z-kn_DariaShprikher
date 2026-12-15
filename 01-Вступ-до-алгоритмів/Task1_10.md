# Task1_10 - Compute the cost of a purchase: the unit price, the quantity, and the discount in percent are given.

### Given

p - unit price (p ≥ 0).

n - quantity (positive integer).

d - discount (%) (0 ≤ d ≤ 100).

### Find

T - total purchase cost after the discount.

### Model

T=p*n*(1-d/100)

### Algorithm

1. Input p.
2. Input n.
3. Input d.
4. Compute T ← p*n*(1-d/100).
5. Output T.
6. End.

### Test

|Test|Input p|Input n|Input d|Expected T|
|---|---|---|---|---|
|1|100|3|10|270|
|2|25.5|4|20|81.6|
|3|50|2|0|100|
|4|50|2|100|0|
