Account_balance = input("Enter account balance")
Withdrawal_amount = input("Enter withdrawal amount")
if Withdrawal_amount >= Account_balance:
    print("Insufficient funds")
else:
    print(int(Account_balance)-int(Withdrawal_amount))