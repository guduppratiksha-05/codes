"""
=====================================
QUESTION 14: PASSWORD STRENGTH CHECKER
=====================================
Write a Python program to check the strength of a password based on its length:

- Less than 6 characters → Weak
- 6 to 10 characters → Medium
- More than 10 characters → Strong
=====================================
"""

password = input("Enter password: ")
length = len(password)

if length < 6:
    strength = "Weak"
elif length <= 10:
    strength = "Medium"
else:
    strength = "Strong"

print("\n----- Password Strength -----")
print("Password Length: ", length, "characters")
print("Password Strength: ", strength)