# Task 2: Input & Variables
student_name = input("Enter Student Full Name: ")
roll_number = input("Enter Roll Number: ")
program = input("Enter Program (e.g., BCA): ")
university = input("Enter University Name: ")
city = input("Enter City: ")
age = int(input("Enter Age: "))
hobby = input("Enter Hobby: ")

print("\n--- Student Profile ---")
print("Full Name:", student_name)
print("Roll Number:", roll_number)
print("Program:", program)
print("University:", university)
print("City:", city)
print("Age:", age)
print("Hobby:", hobby)


# Task 3: Operators Demonstration

print("\n--- Operators Demonstration ---")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Arithmetic operators
print("\nArithmetic Operators:")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a % b =", a % b)
print("a ** b =", a ** b)
print("a // b =", a // b)

# Assignment operators
print("\nAssignment Operators:")
x = a
x += b
print("x += b =", x)
x -= b
print("x -= b =", x)

# Comparison operators
print("\nComparison Operators:")
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

# Logical operators
print("\nLogical Operators:")
print("a > 0 and b > 0:", a > 0 and b > 0)
print("a > 0 or b > 0:", a > 0 or b > 0)
print("not(a > b):", not(a > b))

# Identity operators
print("\nIdentity Operators:")
print("a is b:", a is b)
print("a is not b:", a is not b)

# Membership operators
print("\nMembership Operators:")
nums = [a, b]
print("a in nums:", a in nums)
print("5 not in nums:", 5 not in nums)


#Task4: Python Strings & Formatting
# Taking user input
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

# String concatenation
full_name = first_name + " " + last_name

# Using escape characters
message = "Welcome\tto\nPython\'s \"String Formatting\" module!"

# Applying at least 5 string methods
upper_name = full_name.upper()
lower_name = full_name.lower()
title_name = full_name.title()
replaced_name = full_name.replace("a", "@")
count_a = full_name.count("a")

# f-strings for formatted output
print("\n--- STRING FORMATTING OUTPUT ---")
print(f"Full Name: {full_name}")
print(f"Uppercase: {upper_name}")
print(f"Lowercase: {lower_name}")
print(f"Title Case: {title_name}")
print(f"Replaced 'a' -> '@': {replaced_name}")
print(f"Count of 'a' in your name: {count_a}")

print("\nMessage with escape characters:")
print(message)


# Bonus Task 6: Save profile to file

choice = input("Do you want to save your profile? (yes/no): ")

if choice == "yes":
    profile_text = """
---------------------------------------
        STUDENT PROFILE SYSTEM
---------------------------------------
Name: Pragya Sinha
Roll No: 2501060120
Course:  BCA (AI & DS)
University: KR MANGALAM UNIVERSITY
City: Delhi
Age: 17
Hobby: cooking & sketching
---------------------------------------
"""

# Writing to file using open()
    with open("student_profile.txt", "w") as file:
        file.write(profile_text)

    print("\nProfile successfully saved to student_profile.txt")

else:
    print("\nProfile not saved.")