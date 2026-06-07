"""
=====================================
QUESTION 1: MOVIE TICKET PRICE
=====================================
Write a Python program to take a person's age as input 
and display the movie ticket fare according to the following rules:

- Below 12 years → ₹100
- 12 to 59 years → ₹200
- 60 years and above → ₹150
=====================================
"""

age = int(input("Enter age: "))

if age < 12:
    fare = 100
elif age < 60:
    fare = 200
else:
    fare = 150

print("\n----- Movie Ticket Fare -----")
print("Age: ", age)
print("Ticket Fare: ₹", fare)