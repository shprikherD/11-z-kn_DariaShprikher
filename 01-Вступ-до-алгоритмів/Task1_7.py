# Compute the distance a car travels in time t at speed v, and the fuel consumption if q liters are used per 100 km.

t=float(input("Enter time (hours):"))
v=float(input("Enter speed (km/h):"))
q=float(input("Enter fuel comsumption per 100 km (liters):"))

if t>0 and v>0 and q>0:
    s=v*t
    Q=(s*q)/100
    
    print("Distance:", round(s,2), "km")
    print("Fuel consumed:", round(Q,2), "liters")
else:
    print("Error: time, speed and fuel consumption must be positive numbers")
    