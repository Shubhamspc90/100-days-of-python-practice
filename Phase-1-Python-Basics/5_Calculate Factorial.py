# Input number
n = int(input("Enter a number: "))

factorial = 1

# Calculate factorial
for i in range(1, n + 1):
    factorial *= i

print("Factorial =", factorial)