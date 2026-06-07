"""
=====================================
QUESTION 16: BMI CATEGORY
=====================================
Write a Python program to take a person's weight and height as input, 
calculate the BMI, and display the BMI category.
=====================================
"""

weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (m): "))

bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal Weight"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

print("\n----- BMI Calculation -----")
print("Weight: ", weight, "kg")
print("Height: ", height, "m")
print("BMI: ", round(bmi, 2))
print("Category: ", category)