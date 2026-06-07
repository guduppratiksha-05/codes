"""
=====================================
QUESTION 13: FRUIT AVAILABILITY CHECKER
=====================================
Write a Python program to check whether a fruit entered by the user 
is available in the following list:

- Apple
- Mango
- Banana

Display whether the fruit is available or not.
=====================================
"""

available_fruits = ["apple", "mango", "banana"]
fruit = input("Enter fruit name: ").lower()

print("\n----- Fruit Availability -----")
if fruit in available_fruits:
    print("Fruit: ", fruit.capitalize())
    print("Status: Available")
else:
    print("Fruit: ", fruit.capitalize())
    print("Status: Not Available")
    print("Available fruits: Apple, Mango, Banana")