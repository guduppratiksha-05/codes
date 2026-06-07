"""
=================================================================
MINI PROJECT: SMART RAILWAY TICKET SYSTEM
=================================================================

Problem Statement:
Develop a Python program for a Smart Railway Ticket System.

The program should:
1. Accept the passenger's name and age as input.
2. Calculate the ticket fare according to the following rules:
   - Age less than 5 years → Free Ticket
   - Age 5–12 years → ₹100
   - Age 13–59 years → ₹250
   - Age 60 years and above → ₹150 (Senior Citizen)
3. Display:
   - Passenger Name
   - Age
   - Ticket Fare
   - Ticket Category (Free Ticket, Child, Adult, Senior Citizen)
=================================================================
"""

name = input("Enter Passenger Name: ")
age = int(input("Enter Age: "))

if age < 5:
    fare = 0
    category = "Free Ticket"

elif age <= 12:
    fare = 100
    category = "Child"

elif age <= 59:
    fare = 250
    category = "Adult"

else:
    fare = 150
    category = "Senior Citizen"

print("\n----- Ticket Details -----")
print("Name :", name)
print("Age :", age)
print("Ticket Fare : ₹", fare)
print("Category :", category)