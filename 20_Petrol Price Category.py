"""
=====================================
QUESTION 20: PETROL PRICE CATEGORY
=====================================
Write a Python program to take the petrol price as input and display:

- Below ₹90 → Cheap
- ₹90–₹110 → Normal
- Above ₹110 → Expensive
=====================================
"""

price = float(input("Enter petrol price (₹): "))

if price < 90:
    category = "Cheap"
elif price <= 110:
    category = "Normal"
else:
    category = "Expensive"

print("\n----- Petrol Price Category -----")
print("Price: ₹", price)
print("Category: ", category)