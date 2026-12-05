# Input number
num = int(input("Enter a number: "))

# Reverse number
reverse_num = int(str(num)[::-1])

# Check palindrome
if num == reverse_num:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")