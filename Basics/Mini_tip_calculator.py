print("The Smart Tip Calculator")
bill = float(input("Enter the Bill amount: "))
tip = float(input("Entrr the tip value in % : "))
payment = (tip / 100) * bill
print("Your Bill is: ", bill)
print("You gave tip: ", payment, "₹ as a tip")
print("Your final payment is: ", payment + bill)