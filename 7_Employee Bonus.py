"""
=====================================
QUESTION 7: EMPLOYEE BONUS
=====================================
Write a Python program to take an employee's years of experience 
as input and display the bonus amount:

- Less than 2 years → No Bonus
- 2–5 years → ₹5000
- More than 5 years → ₹10000
=====================================
"""

exp = int(input("Enter experience (years): "))

if exp < 2:
    bonus = 0
elif exp <= 5:
    bonus = 5000
else:
    bonus = 10000

print("\n----- Employee Bonus -----")
print("Experience: ", exp, "years")
print("Bonus: ₹", bonus)