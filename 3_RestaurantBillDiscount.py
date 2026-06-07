"""
=====================================
QUESTION 3: RESTAURANT BILL DISCOUNT
=====================================
Write a Python program to take the bill amount as input 
and calculate the final bill after applying the discount:

- Below ₹1000 → No Discount
- ₹1000–₹3000 → 10% Discount
- Above ₹3000 → 20% Discount
=====================================
"""

bill = float(input("Enter bill amount (₹): "))

if bill < 1000:
    discount = 0
elif bill <= 3000:
    discount = bill * 0.10
else:
    discount = bill * 0.20

final_bill = bill - discount

print("\n----- Bill Summary -----")
print("Original Bill: ₹", bill)
print("Discount: ₹", discount)
print("Final Bill: ₹", final_bill)