"""
=====================================
QUESTION 11: USERNAME CHECKER
=====================================
Write a Python program to check whether the entered username is 'admin' 
and display:

- Access Granted
- Access Denied
=====================================
"""

correct_username = "admin"
username = input("Enter username: ")

print("\n----- Username Verification -----")
if username == correct_username:
    print("Username: ", username)
    print("Status: Access Granted")
else:
    print("Username: ", username)
    print("Status: Access Denied")