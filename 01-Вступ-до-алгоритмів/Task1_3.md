1. Given

a,b,c - sides of a rectangular cuboid.

Constraints: a>0, b>0, c>0.

2. Find

V - volume of rectangular cuboid

S - total surface area of rectangular cuboid

3. Model 

V=a*b*c

S=2*(a*b+a*c+b*c)

4. Algorithm

Enter the length of side a.

Enter the length of side b.

Enter the length of side c.

Calculate the volume of rectangular cuboid by multiplying the sides.

Calculate the total surface area of a rectangular cuboid by multiplying the sum of the areas of its three unique faces by two.

Display the calculated volume and area.

End the algorithm.

5. Tests

|Test|Input a|Input b|Input c|Expected V|Expected S|
|---|---|---|---|---|---|
|1|2|3|4|24|52|
|2|1|1|1|1|6|
|3 (edge case)|0.01|2|2|0.04|8.08|
