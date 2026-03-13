# Myles Buchanan 
# 03/08/2026
# Geometry Calculator
# Create a menu-driven program that calculates the area and perimeter/circumference of circles and 
#   rectangles by importing functions from separate modules.

# Challenge Add input validation. After the user makes a menu choice, ensure that all inputs they provide (radius, width, height) are positive numbers. 
# If they enter zero, a negative number, or text, print an error and re-prompt for that value.

import Circle as c
import Rectangle as r


print("\nWelcome to The Geometry Calculator")
print("-----------------------------------")
print("1. Calculate the Area of a Circle")
print("2. Calculate the Circumference of a Circle")
print("3. Calculate the Area of a Rectangle")
print("4. Calculate the Perimeter of a Rectangle")
print("5. Exit")

choice = input("\nPick an option (1-5): ")


