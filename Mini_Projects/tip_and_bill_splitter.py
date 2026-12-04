"""
Title: Tip and Bill Splitter
Description: Calculates the total bill including a percentage tip and splits the final amount evenly among a specified number of people.
"""

total_bill = float(input("Enter total bill amount: "))
tip_percent = float(input("Enter tip percentage (e.g., 10 for 10%): "))
num_people = int(input("Enter number of people: "))

if num_people <= 0:
    print("Number of people must be greater than 0.")
else:
    tip_amount = total_bill * (tip_percent / 100)
    final_amount = total_bill + tip_amount
    per_person = final_amount / num_people
    print(f"Total with tip: {final_amount:.2f}")
    print(f"Each person pays: {per_person:.2f}")