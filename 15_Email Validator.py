"""
=====================================
QUESTION 15: EMAIL VALIDATOR
=====================================
Write a Python program to check whether an email address contains the '@' symbol 
and display:

- Valid Email
- Invalid Email
=====================================
"""

email = input("Enter email: ")

print("\n----- Email Validation -----")
if "@" in email:
    print("Email: ", email)
    print("Status: Valid Email")
else:
    print("Email: ", email)
    print("Status: Invalid Email")