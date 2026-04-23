# ax2+bx+c=0
# Discriminant (D) = b² - 4ac

# যদি D > 0 → দুইটা real & আলাদা root
# যদি D == 0 → দুইটা real & equal root
# যদি D < 0 → root imaginary হবে 
# Hafiz Vaiya (:

import math

def quadratic_roots(x, y, z):
    d = y*y - 4*x*z
    if d > 0:
        root1 = (-y + math.sqrt(d)) / (2*x)
        root2 = (-y - math.sqrt(d)) / (2*x)
        return root1, root2
    elif d == 0:
        root = -y / (2*x)
        return root
    else:
        return "Real root nai (Imaginary roots)"
    
# User theke input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

Quadratic = quadratic_roots(a, b, c)

#function call & printing result   
print("Quadratic roots:", Quadratic)