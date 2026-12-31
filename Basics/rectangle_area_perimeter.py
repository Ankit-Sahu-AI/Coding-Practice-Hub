"""
Title: Rectangle Area and Perimeter Calculator
Description: Calculates and displays the area and perimeter of a rectangle based on user-provided short and tall side lengths.
"""

short = int(input("enter short value: "))
tall = int(input("enter tall value: "))
area = short * tall
perimeter = 2 * (short + tall)
print ("The area of rectangle", area)
print ("The perimeter of rectangle", perimeter