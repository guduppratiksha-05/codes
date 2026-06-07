"""
=====================================
QUESTION 4: TRAFFIC SIGNAL SYSTEM
=====================================
Write a Python program to take a traffic signal color as input 
and display:

- Red → Stop
- Yellow → Ready
- Green → Go
- Any other color → Invalid Signal
=====================================
"""

signal = input("Enter signal color (Red/Yellow/Green): ").lower()

print("\n----- Traffic Signal -----")
if signal == "red":
    print("Signal Color: Red")
    print("Action: Stop")
elif signal == "yellow":
    print("Signal Color: Yellow")
    print("Action: Ready")
elif signal == "green":
    print("Signal Color: Green")
    print("Action: Go")
else:
    print("Signal Color: ", signal)
    print("Action: Invalid Signal")