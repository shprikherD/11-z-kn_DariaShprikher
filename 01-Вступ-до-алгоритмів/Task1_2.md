# Task1_2 -Compute the circumference of a circle and the area of a disk from the radius.

### Given

r - radius of a circle

Constraints:r>0

### Find

C - the circumference of a circle

S - the area of a disk

### Model 

C=2*pi*r

S=pi*r**2

### Algorithm

1. Input r.
2. Compute C ← 2 * pi * r.
3. Compute S ← pi * r².
4. Output C, S.
5. End.

### Tests 

|Test|Input r|Expected C|Expected S|
|---|---|---|---|
|1|3|18.8496|28.2743|
|2|5|31.4159|78.5398|
|3|1.5|9.4248|7.0686|
|4(edge case)|0.01|0.0628|0.0003|
