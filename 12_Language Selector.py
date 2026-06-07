"""
=====================================
QUESTION 12: LANGUAGE SELECTOR
=====================================
Write a Python program to accept a language choice (English, Hindi, or Marathi) 
and display an appropriate welcome message.
=====================================
"""

lang = input("Enter language (English/Hindi/Marathi): ").lower()

print("\n----- Welcome Message -----")
if lang == "english":
    print("Welcome!")
elif lang == "hindi":
    print("स्वागत है!")
elif lang == "marathi":
    print("स्वागत आहे!")
else:
    print("Language Not Supported")