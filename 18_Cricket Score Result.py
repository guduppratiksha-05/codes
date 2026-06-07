"""
=====================================
QUESTION 18: CRICKET SCORE RESULT
=====================================
Write a Python program to take a cricket player's score as input and display:

- 100 or more → Century
- 50–99 → Half Century
- 30–49 → Good Score
- Below 30 → Needs Improvement
=====================================
"""

score = int(input("Enter score: "))

if score >= 100:
    result = "Century"
elif score >= 50:
    result = "Half Century"
elif score >= 30:
    result = "Good Score"
else:
    result = "Needs Improvement"

print("\n----- Cricket Score -----")
print("Score: ", score)
print("Result: ", result)