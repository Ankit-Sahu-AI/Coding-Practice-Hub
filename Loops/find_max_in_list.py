"""
Title: Find Maximum Number in List
Description: Iterates through a list of integers using a for loop to determine and print the largest value.
"""

List1 = [73,83,52,84,10,29,28]

Max = 0

for i in List1:
    if Max < i :
        Max = i
        
print (Max)