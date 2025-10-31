a = int(input("Enter Your 1st Number: "))
b = int(input("Enter Your 2nd Number: "))
c = int(input("Enter Your 3rd Number: "))

if a>=b and a>=c:
    print("largest Number Is: ",a)
elif b>=a and b>=c:
    print("Largest Number Is: ",b)
else:
    print("Largest Number Is: ",c)
