# Task1_7 - Compute the distance a car travels in time t at speed v, and the fuel consumption if q liters are used per 100 km.

### Given

t - travel time (hours).

v - car speed (km/h).

q - fuel consumption per 100 km (liters).

Constraints: t>0, v>0, q>0.

### Find

s - distance travelled (km).

Q - total fuel consumed (liters).

### Model

s=t*v

Q=(s*q)/100

### Algorithm

1. Input t.
2. Input v.
3. Input q.
4. Compute s ← v * t.
5. Compute Q ← d * q / 100.
6. Output s, Q.
7. End.

### Test 

|Test|Input t|Input v|Input q|Expected s|Expected Q|
|---|---|---|---|---|---|
|1|0.5|60|7|30|2.1|
|2|2|80|8|160|12.8|
|3|1.5|40|6|60|3.6|
