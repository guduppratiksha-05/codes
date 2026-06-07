"""
=====================================
QUESTION 17: LOAN ELIGIBILITY
=====================================
Write a Python program to determine whether a person is eligible for a loan 
based on the following conditions:

- Age ≥ 21 years
- Salary ≥ ₹25000

Display Eligible or Not Eligible.
=====================================
"""

age = int(input("Enter age: "))
salary = float(input("Enter salary (₹): "))

print("\n----- Loan Eligibility Check -----")
print("Age: ", age)
print("Salary: ₹", salary)

if age >= 21 and salary >= 25000:
    print("Status: Eligible")
else:
    print("Status: Not Eligible")
    if age < 21:
        print("Reason: Age must be 21 or above")
    if salary < 25000:
        print("Reason: Salary must be ₹25000 or above")