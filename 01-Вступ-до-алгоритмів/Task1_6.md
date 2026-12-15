# Task1_6 - Compute the distance between two points on a plane from their coordinates.

### Given

(x1;y1) - coordinates of point A

(x2;y2) - coordinates of point B

### Find

d - distance between points A and B

### Model

d=sqrt((x2-x1)^2+(y2-y1)^2)

### Algorithm

1. Input x1, y1.
2. Input x2, y2.
3. Compute dx ← x2 - x1.
4. Compute dy ← y2 - y1.
5. Compute d ← √(dx² + dy²).
6. Output d.
7. End.

### Test

|Test|Input x1|Input y1|Input x2|Input y2|Expected d|
|---|---|---|---|---|---|
|1|0|1|2|3|2.83|
|2|2|3|2|3|0|
|3|0.5|1.5|2.5|4.5|3.61|
