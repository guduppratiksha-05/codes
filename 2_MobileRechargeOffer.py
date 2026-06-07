"""
=====================================
QUESTION 2: MOBILE RECHARGE OFFER
=====================================
Write a Python program to take the recharge amount as input 
and display the applicable cashback offer:

- Below ₹199 → No Offer
- ₹199–₹399 → 5% Cashback
- ₹400–₹799 → 10% Cashback
- ₹800 and above → 15% Cashback
=====================================
"""

amount = int(input("Enter recharge amount (₹): "))

if amount < 199:
    print("\n----- Recharge Details -----")
    print("Recharge Amount: ₹", amount)
    print("Offer: No Offer")
elif amount <= 399:
    cashback = amount * 0.05
    print("\n----- Recharge Details -----")
    print("Recharge Amount: ₹", amount)
    print("Cashback: 5% (₹{})" .format(cashback))
    print("Final Amount: ₹", amount - cashback)
elif amount <= 799:
    cashback = amount * 0.10
    print("\n----- Recharge Details -----")
    print("Recharge Amount: ₹", amount)
    print("Cashback: 10% (₹{})" .format(cashback))
    print("Final Amount: ₹", amount - cashback)
else:
    cashback = amount * 0.15
    print("\n----- Recharge Details -----")
    print("Recharge Amount: ₹", amount)
    print("Cashback: 15% (₹{})" .format(cashback))
    print("Final Amount: ₹", amount - cashback)