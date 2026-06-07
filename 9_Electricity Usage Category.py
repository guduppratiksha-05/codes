"""
=====================================
QUESTION 9: ELECTRICITY USAGE CATEGORY
=====================================
Write a Python program to take the number of electricity units consumed 
and display the usage category:

- 0–100 → Low Usage
- 101–300 → Medium Usage
- Above 300 → High Usage
=====================================
"""

units = int(input("Enter consumed units: "))

if units <= 100:
    category = "Low Usage"
elif units <= 300:
    category = "Medium Usage"
else:
    category = "High Usage"

print("\n----- Electricity Usage -----")
print("Units Consumed: ", units)
print("Usage Category: ", category)