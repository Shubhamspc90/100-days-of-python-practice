# Input string
text = input("Enter a string: ")

# Count frequency
for char in set(text):
    print(char, ":", text.count(char))
    
    
