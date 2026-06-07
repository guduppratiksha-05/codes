"""
=====================================
QUESTION 19: STUDENT ATTENDANCE CHECKER
=====================================
Write a Python program to take a student's attendance percentage as input 
and determine:

- 75% or above → Allowed for Exam
- Below 75% → Not Allowed
=====================================
"""

attendance = float(input("Enter attendance percentage: "))

print("\n----- Attendance Status -----")
print("Attendance: ", attendance, "%")

if attendance >= 75:
    print("Status: Allowed for Exam")
else:
    print("Status: Not Allowed for Exam")
    print("Required: 75% or above")