"""
=====================================
QUESTION 10: TEMPERATURE CHECKER
=====================================
Write a Python program to take the temperature as input 
and display whether the weather is:

- Cold
- Normal
- Hot
=====================================
"""

temp = float(input("Enter temperature (°C): "))

if temp < 20:
    weather = "Cold"
elif temp <= 35:
    weather = "Normal"
else:
    weather = "Hot"

print("\n----- Weather Status -----")
print("Temperature: ", temp, "°C")
print("Weather: ", weather)