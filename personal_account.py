from amount import Amount


class PersonalAccount:
    def __init__(self, account_number, account_holder):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = 0.0
        self.transactions = []

    def deposit(self, amount):
        amount = float(amount)

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        transaction = Amount(amount, "DEPOSIT")
        self.transactions.append(transaction)

        self.balance += amount

        print(f"Deposited: {amount:.2f}")

    def withdraw(self, amount):
        amount = float(amount)

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Not enough money in the account.")
            return

        transaction = Amount(amount, "WITHDRAWAL")
        self.transactions.append(transaction)

        self.balance -= amount

        print(f"Withdrawn: {amount:.2f}")

    def print_transaction_history(self):
        if len(self.transactions) == 0:
            print("No transactions yet.")
            return

        print("Transaction History:")

        for transaction in self.transactions:
            print(transaction)

    def get_balance(self):
        return self.balance

    def get_account_number(self):
        return self.account_number

    def set_account_number(self, account_number):
        self.account_number = account_number

    def get_account_holder(self):
        return self.account_holder

    def set_account_holder(self, account_holder):
        self.account_holder = account_holder

    def __str__(self):
        return (
            f"Account Number: {self.account_number}\n"
            f"Account Holder: {self.account_holder}\n"
            f"Balance: {self.balance:.2f}"
        )

    def __add__(self, amount):
        self.deposit(amount)
        return self

    def __sub__(self, amount):
        self.withdraw(amount)
        return self
