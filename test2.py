class Account:
    def __init__(self, account_id, name, balance=0):
        self.ID = account_id
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
            return

        self.balance -= amount
        self.transactions.append(f"Withdrew {amount}")

    def display_balance(self):
        print(f"\nAccount: {self.name}")
        print(f"ID: {self.ID}")
        print(f"Balance: {self.balance}")

    def display_transactions(self):
        print("\n------- Transactions -------")

        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            print(transaction)


class Bank:
    def __init__(self):
        self.next_id = 1
        self.accounts = {}

    def add_account(self, name):
        account = Account(self.next_id, name)
        self.accounts[self.next_id] = account

        print(f"Account created!")
        print(f"Name: {name}")
        print(f"ID: {self.next_id}")

        self.next_id += 1

    def display_accounts(self):
        print("\n------- Accounts -------")

        if not self.accounts:
            print("No existing accounts.")
            return

        for account in self.accounts.values():
            print(
                f"Name: {account.name} | "
                f"ID: {account.ID}"
            )

    def get_account(self, account_id):
        return self.accounts.get(account_id)


bdo = Bank()


def account_menu(account):
    while True:
        print(f"\n--- {account.name}'s Account ---")
        print("1. Display Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Display Transactions")
        print("5. Back")

        try:
            choice = int(input("Choose: "))
        except ValueError:
            print("Invalid input")
            continue

        if choice == 1:
            account.display_balance()

        elif choice == 2:
            amount = float(input("Deposit amount: "))
            account.deposit(amount)

        elif choice == 3:
            amount = float(input("Withdraw amount: "))
            account.withdraw(amount)

        elif choice == 4:
            account.display_transactions()

        elif choice == 5:
            break

        else:
            print("Invalid choice")


def main():
    while True:
        print("\n===== BDO =====")
        print("1. Add Account")
        print("2. Select Account")
        print("3. Display Accounts")
        print("4. Exit")

        try:
            choice = int(input("Choose: "))
        except ValueError:
            print("Invalid input")
            continue

        if choice == 1:
            name = input("Enter account name: ")
            bdo.add_account(name)

        elif choice == 2:
            if not bdo.accounts:
                print("No accounts available.")
                continue

            bdo.display_accounts()

            try:
                account_id = int(input("Enter Account ID: "))
            except ValueError:
                print("Invalid ID")
                continue

            account = bdo.get_account(account_id)

            if account:
                account_menu(account)
            else:
                print("Account not found")

        elif choice == 3:
            bdo.display_accounts()

        elif choice == 4:
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


main()