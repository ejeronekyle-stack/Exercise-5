# Calculate the length of a string
my_string = "Hello Jerone"
print("Length of string:", len(my_string))

# Count the number of characters in a string
my_string = "Kyle"
count = len(my_string)
print("Number of characters:", count)

# Replace all occurrences of the first character with $ except the first one
my_string = "esto jerone kyle"
first_char = my_string[0]
modified_string = first_char + my_string[1:].replace(first_char, "$")
print("Modified string:", modified_string)

# Swap the first two characters of two strings and join them
str1 = "abc"
str2 = "xyz"

new_str1 = str2[:2] + str1[2:]
new_str2 = str1[:2] + str2[2:]

result = new_str1 + " " + new_str2
print("Swapped strings:", result)

# Concatenate 4 variables with spaces
a = "Python"
b = "is"
c = "very"
d = "powerful"

result = a + " " + b + " " + c + " " + d
print("Concatenated string:", result)

# Concatenate two strings from user input
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

result = str1 + " " + str2
print("Concatenated string:", result)

# Concatenate name and age in a paragraph
name = "Jerone"
age = 20

paragraph = "My name is " + name + " and I am " + str(age) + " years old."
print(paragraph)
