
# ATM Transaction Sequence Simulation

print("===== ATM TRANSACTION SYSTEM =====")

balance = 1000.0
maximum_withdrawal = 5000.0

total_deposits = 0.0
total_withdrawals = 0.0

successful_transactions = 0
rejected_transactions = 0

transaction_history = []

print("Initial Balance: Rs.", balance)

n = int(input("\nHow many transactions? "))

if n <= 0:

    print("Invalid number of transactions")

else:

    for i in range(n):

        print("\n===== TRANSACTION", i + 1, "=====")

        action = input(
            "Enter deposit or withdraw: "
        ).lower().strip()

        amount = float(input("Enter amount: "))

        if amount <= 0:

            print("Invalid amount")
            rejected_transactions += 1
            transaction_history.append(
                [action, amount, "Rejected"]
            )

        elif action == "deposit":

            balance += amount
            total_deposits += amount
            successful_transactions += 1

            print("Deposit successful")
            print("Updated Balance: Rs.", balance)

            transaction_history.append(
                [action, amount, "Successful"]
            )

        elif action == "withdraw":

            if amount > maximum_withdrawal:

                print("Withdrawal limit exceeded")
                rejected_transactions += 1

                transaction_history.append(
                    [action, amount, "Rejected"]
                )

            elif amount > balance:

                print("Insufficient balance")
                rejected_transactions += 1

                transaction_history.append(
                    [action, amount, "Rejected"]
                )

            else:

                balance -= amount
                total_withdrawals += amount
                successful_transactions += 1

                print("Withdrawal successful")
                print("Updated Balance: Rs.", balance)

                transaction_history.append(
                    [action, amount, "Successful"]
                )

        else:

            print("Invalid transaction type")
            rejected_transactions += 1

            transaction_history.append(
                [action, amount, "Rejected"]
            )

    print("\n===== TRANSACTION HISTORY =====")

    for i, transaction in enumerate(transaction_history, 1):

        print("\nTransaction:", i)
        print("Type:", transaction[0])
        print("Amount: Rs.", transaction[1])
        print("Status:", transaction[2])

    print("\n===== FINAL TRANSACTION SUMMARY =====")

    print("Initial Balance: Rs. 1000")
    print("Total Deposits: Rs.", round(total_deposits, 2))
    print("Total Withdrawals: Rs.", round(total_withdrawals, 2))

    print("Successful Transactions:", successful_transactions)
    print("Rejected Transactions:", rejected_transactions)

    print("Final Account Balance: Rs.", round(balance, 2))

    print("\nThank you for using ATM!")
