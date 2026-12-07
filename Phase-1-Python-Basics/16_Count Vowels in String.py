# Input string
text = input("Enter a string: ")

count = 0

# Count vowels
for char in text.lower():
    if char in "aeiou":
        count += 1

print("Vowels:", count)