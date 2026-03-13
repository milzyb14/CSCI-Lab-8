# Myles Buchanan 
# 03/08/2026
# Geometry Calculator
# Create a menu-driven program that calculates the area and perimeter/circumference of circles and 
#   rectangles by importing functions from separate modules.

# Challenge Add input validation. After the user makes a menu choice, ensure that all inputs they provide (radius, width, height) are positive numbers. 
# If they enter zero, a negative number, or text, print an error and re-prompt for that value.

#alias because 
import Circle as c
import Rectangle as r


while True:
    print("\nWelcome to The Geometry Calculator!")
    print("-----------------------------------")
    print("1. Calculate the Area of a Circle")
    print("2. Calculate the Circumference of a Circle")
    print("3. Calculate the Area of a Rectangle")
    print("4. Calculate the Perimeter of a Rectangle")
    print("5. Exit")

    choice = input("\nPick an option (1-5): ")

    if choice == '1':
        radius = float(input("\nEnter the radius of the circle: "))
        if radius <= 0:
            print("\nError: Radius must be a positive number.")
            continue
        result = c.area(radius)
        print(f"\nThe area of the circle is: {result:.2f}")

    elif choice == '2':
        radius = float(input("\nEnter the radius of the circle: "))
        if radius <= 0:
            print("\nError: Radius must be a positive number.")
            continue 
        result = c.circumference(radius)
        print(f"\nThe circumference of the circle is: {result:.2f}")
    
    elif choice == '3': 
        width = float (input("\nEnter the width of the rectangle: "))
        if width <= 0:
            print("\nError: Width must be a positive number.")
            continue 
        height = float (input("\nEnter the height of the rectangle: "))
        if height <= 0:
            print("\nError: Height must be a positive number.")
            continue
        result = r.area(width, height)
        print(f"\nThe area of the rectangle is: {result:.2f}")    

    elif choice == '4':
        width = float(input("\nEnter the width of the rectangle: "))
        if width <= 0:
            print("\nError: Width must be a positive number.")
            continue
        height = float(input("\nEnter the height of the rectangle: "))
        if height <= 0:
            print("\nError: Height must be a positive number.")
            continue
        result = r.perimeter(width, height)
        print(f"\nThe perimeter of the rectangle is: {result:.2f}")

    elif choice == '5':
        print("\nThank you, see you another time!")
        break 

# My easter egg, because why not?
    elif choice == '6':
        print("\nWould you like a rant?")
        rant_choice = input("Type 'yes' or no': ").lower()
        if rant_choice == 'yes':
            print("\nDon't patronize me.")
        else:
            print("\nGood choice.")

    else :
        print("\nInvalid choice. Please select a number between 1 and 5.\n")

    input ("\nPress Enter to continue...")

