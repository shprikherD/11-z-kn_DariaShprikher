# An age and a sex (m / f) are given. Determine whether the person is entitled to reduced-fare travel: everyone under 18; women from 60, men from 65.

age, sex = input("Enter age and sex: ").split()
age = int(age)

if age < 0 or (sex != "m" and sex != "f"):
    print("error")
elif age < 18 or (sex == "f" and age >= 60) or (sex == "m" and age >= 65):
    print("yes")
else:
    print("no")
