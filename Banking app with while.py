#Bank Account Simulation
balance = 100000
isRunning = True

while isRunning:
    print("\nWelcome to the Bank Account")
    options = input("Enter your choice (1. Check Balance, 2. Deposit, 3. Withdraw, 4. Exit): ").strip()
    print("Your choice is:", options)

    if options == "1":
        print("Your current balance is:", balance)

    elif options == "2":
        deposit_amount = int(input("Enter the amount you want to deposit: "))
        if deposit_amount > 0:
            balance += deposit_amount
            print("Deposit successful. Your new balance is:", balance)
        else:
            print("Enter a positive amount to deposit.")

    elif options == "3":
        withdraw_amount = int(input("Enter the amount you want to withdraw: "))
        if withdraw_amount <= 0:
            print("Enter a positive amount to withdraw.")
        elif withdraw_amount <= balance:
            balance -= withdraw_amount
            print("Withdrawal successful. Your new balance is:", balance)
        else:
            print("Insufficient funds. Your balance is:", balance)

    elif options == "4":
        isRunning = False
        print("Thank you for using the Bank Account. Goodbye!")

    else:
        print("Select a valid option 1, 2, 3, or 4.")