import math

a=int(input("Enter your 1st num: "))
b=int(input("Enter your 2nd num: "))
c=int(input("Enter your 3rd num: "))

d = (b*b)-(4*a*c)
if d==0:
    x = -b/2*a
    print("Roots Are Equal",x)
elif d>0:
    x1=(-b+math.sqrt(d))/(2*a)
    x2=(-b-math.sqrt(d))/(2*a)
    print("Roots Are X1 & x2",x1,x2)
else:
    print("Roots Is imaginary")
            
