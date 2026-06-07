"""
=====================================
QUESTION 6: ATM PIN VERIFICATION
=====================================
Write a Python program to check whether the entered ATM PIN is correct. 
The correct PIN is 1234.
=====================================
"""

correct_pin = 1234
pin = int(input("Enter PIN: "))

print("\n----- PIN Verification -----")
if pin == correct_pin:
    print("Status: Correct PIN")
    print("Access: Granted")
else:
    print("Status: Incorrect PIN")
    print("Access: Denied")