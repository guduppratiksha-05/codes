"""
=====================================
QUESTION 8: ONLINE SHOPPING DELIVERY CHARGE
=====================================
Write a Python program to take the order amount as input 
and determine the delivery charge:

- Above ₹1000 → Free Delivery
- ₹500–₹1000 → ₹50
- Below ₹500 → ₹100
=====================================
"""

amount = float(input("Enter order amount (₹): "))

if amount > 1000:
    charge = 0
    delivery = "Free Delivery"
elif amount >= 500:
    charge = 50
    delivery = "Paid Delivery"
else:
    charge = 100
    delivery = "Paid Delivery"

print("\n----- Delivery Details -----")
print("Order Amount: ₹", amount)
print("Delivery Status: ", delivery)
print("Delivery Charge: ₹", charge)
print("Total Amount: ₹", amount + charge)