total_amount = float(input("Enter total amount to be paid: $"))

paid_amount = float(input("Enter amount paid: $"))

change = paid_amount - total_amount

if change < 0:
    print("Not enough money paid. You still owe $", abs(change))
else:
    print("Change to be returned: $", round(change, 2))
