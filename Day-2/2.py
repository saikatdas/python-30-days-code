# Strings Basics
"""
Strings in Python are ordered sequences of zero or more characters.
can be single quote \' or double quote \"
spaces are characters, so the string is not empty.
"""
print(("Please enter your name"))
name = input()
print(("Please enter your age "))
age = input()
print("Your name is " + name + " And your age is " + age)

"""
Investigate what happens when you try to assign a value to a variable that you’ve already defined. 
Try printing the variable before and after you reuse the name.
"""
print(a)
a = 5
print(a)

"""
Below you’ll find some code with a number of errors. 
Try to go through the program line by line and fix the issues in the code. 
I’d encourage you to try running the program while you’re working on it, as reading the error messages is great practice for debugging your own programs.

"""

hourly_wage = input("Please enter your hourly wage:")

hourlywage = print("Hourly wage: ")
print(hourlywage)
hours_worked = print("Hours worked: ")
print(hours_worked)

hours_worked = input("How many hours did you work this week? ")
