balance = 100000

for _ in range(4):
    choice = input("1.Balance  2.Deposit  3.Withdraw  4.Exit: ")

    if choice == "1":
        print("Balance:", balance)
    elif choice == "2":
        balance += int(input("Deposit amount: "))
        print("New Balance:", balance)
    elif choice == "3":
        amt = int(input("Withdraw amount: "))
        if amt <= balance:
            balance -= amt
            print("New Balance:", balance)
        else:
            print("Not enough balance")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")