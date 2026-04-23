
def factorial(n):
    if n == 0 or n == 1:   
        return 1
    else:
        return n * factorial(n - 1)  # recursive call
    
# User theke input
num = int(input("Enter a number: "))

# Function call & printing result
print("Factorial of", num, "is:", factorial(num))
