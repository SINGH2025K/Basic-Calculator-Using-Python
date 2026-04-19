def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    if b != 0:
        return a / b
    else:
        return "Error! Division by zero."

print("Simple Calculator")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

ch = input("Enter choice (1/2/3/4): ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if ch == '1':
    print("Result : ", add(num1,num2))
elif ch == '2':
    print("Result : ", subtract(num1,num2))
elif ch == '3':
    print("Result : ", multiply(num1,num2))
elif ch == '4':
    print("Result : ", divide(num1,num2))
else:
    print("Invalid Input")