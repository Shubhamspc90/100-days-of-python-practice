# Input numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Input operation
operator = input("Enter operation (+,-,*,/): ")

if operator == "+":
    print(a + b)

elif operator == "-":
    print(a - b)

elif operator == "*":
    print(a * b)

elif operator == "/":
    if b != 0:
        print(a / b)
    else:
        print("Division by zero not allowed")

else:
    print("Invalid Operator")