import math

def scalene_triangle_area(a, b, c):
    # Triangle condition
    if a + b > c and a + c > b and b + c > a:
        
        s = (a + b + c) / 2
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        return area
    else:
        return "Invalid triangle sides"


# User input
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

# Result
result = scalene_triangle_area(a, b, c)
print("Triangle Area:", result)
