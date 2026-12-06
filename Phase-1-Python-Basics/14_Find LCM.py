# Input two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Save original values
x, y = a, b

# Find GCD
while b:
    a, b = b, a % b

gcd = a

# Find LCM
lcm = (x * y) // gcd

print("LCM =", lcm)