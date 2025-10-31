import math 

a = float(input("Enter Your 1st Arm: "))
b = float(input("Enter Your 2nd Arm: "))
c = float(input("Enter Your 3rd Arm: "))

if (a+b) > c and (b+c) > a and (a+c) > b:
    s = a+b+c / 2
    Area = math.sqrt(s*(s-a)*(s-b)*(s-c))
    print("Your Tringle Area Is :",Area)
else:
    print("Tringale Area Is not Possible")
