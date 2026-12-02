# Convert a temperature from degrees Celsius to degrees Fahrenheit.

c=float(input("Enter temperature in degrees Celcius:"))

if c<-273.15:
    print("Error: Temperature cannot be below absolute zero.")
else:
    f=c*1.8+32
    print("Temperature in degrees Fahrenheit:",f)
