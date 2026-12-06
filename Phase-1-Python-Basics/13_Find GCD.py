# Input two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Euclidean Algorithm
while b != 0:
    a, b = b, a % b

print("GCD =", a)