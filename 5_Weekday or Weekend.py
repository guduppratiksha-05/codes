"""
=====================================
QUESTION 5: WEEKDAY OR WEEKEND
=====================================
Write a Python program to take the name of a day as input 
and determine whether it is a Weekday or Weekend.
=====================================
"""

day = input("Enter day name: ").lower()

weekdays = ["monday", "tuesday", "wednesday", "thursday", "friday"]
weekends = ["saturday", "sunday"]

if day in weekdays:
    day_type = "Weekday"
elif day in weekends:
    day_type = "Weekend"
else:
    day_type = "Invalid Day"

print("\n----- Day Classification -----")
print("Day: ", day.capitalize())
print("Type: ", day_type)