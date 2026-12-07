current_balance = float(input("what is your current balance?"))
transfer_amount = float(input("how much would you like to transfer?"))
levied_fee = 1.1 * transfer_amount
if levied_fee > current_balance or levied_fee<=0:
    print("you cannot make this transfer")
elif levied_fee <= current_balance:
    print("your transfer of", levied_fee, "cedis has been completed successfully")
if  levied_fee <= 0:
    print("invalid transfer amount. Please enter a positive value.")
