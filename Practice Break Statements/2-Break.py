print("Purchase Amount Validation System")

while True:
    amount = float(input("Enter purchase amount: ₹"))

    # Stop the program if a negative amount is entered
    if amount < 0:
        print("Negative amount entered. System stopped.")
        break

    # Ignore purchase amount equal to 0
    if amount == 0:
        continue

    # Print only purchase amounts greater than 1000
    if amount > 1000:
        print("Valid Purchase Amount: ₹", amount)