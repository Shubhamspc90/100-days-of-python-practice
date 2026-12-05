# Input number
num = input("Enter a number: ")

total = 0

# Add each digit
for digit in num:
    total += int(digit)

print("Sum of digits:", total)