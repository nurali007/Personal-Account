from personal_account import PersonalAccount


def main():
    account = PersonalAccount(1001, "Nurali")

    print("Personal Account Management")
    print(account)

    deposit_amount = float(input("Enter amount to deposit: "))
    account.deposit(deposit_amount)

    withdrawal_amount = float(input("Enter amount to withdraw: "))
    account.withdraw(withdrawal_amount)

    print("Current Balance:", account.get_balance())

    account.print_transaction_history()


if __name__ == "__main__":
    main()
