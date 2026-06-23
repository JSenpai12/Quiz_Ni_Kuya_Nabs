# Bank Account

class Bank:
    def __init__(self):
        self.BID = 0
        self.accounts = []
        self.accounts_objects = {}
    
    def displayAccounts(self):
        print("-------------- Accounts ---------------")

        if not self.accounts:
            print("No existing accounts")
        else:
            for account in self.accounts:
                for acc_name, acc_id in account.items():
                    print(f"Account name: {acc_name} | Account ID: {acc_id}")
        print("---------------------------------------")

    def addBankID(self):
        self.BID += 1
    
    def addAccount(self, acc_name):
        account = {acc_name : self.BID}
        self.accounts.append(account)

class Account:
    def __init__(self, balance, ID, acc_name):
        self.balance = balance
        self.transactions = []
        self.ID = ID
        self.acc_name = acc_name

    def display_balance(self):
        display = f"{self.acc_name} Account1 Balance: ${self.balance}"
        print(display)
    
    def display_transactions(self):
        print("------- Transactions -------")
        if not self.transactions:
            print("None")
        for transaction in self.transactions:
            print(transaction)
        print("------------------------------")
        
    
    def deposit(self, amount):
        self.balance += amount
        display = f"{self.acc_name} Deposit +${amount}"
        self.transactions.append(display)
        print(display)

    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
            return None
        self.balance -= amount
        display = f"{self.acc_name} withdrawn -${amount}"
        self.transactions.append(display)
        print(display)

bdo = Bank()

def main():
    
    running = True

    while running:
        menu = """
        BDO (Banko baDawni? Oo)
        1. Add Account
        2. Select Account
        3. Exit
        """
        print(menu)

        try:
            selector = int(input("Choose a number: "))
        except:
            print("Invalid input")
        
        if selector == 1:
            add_account()

        elif selector == 2:
            select_account()

        elif selector == 3:
            running = False
        else:
            print("Invalid input")

def add_account():
    acc_name= input("Add account: ")
    bdo.addBankID()
    bdo.addAccount(acc_name)

def select_account():
    bdo.displayAccounts()
    if not bdo.accounts:
        return None
    
    
    acc_id = int(input("Enter Account ID: "))

    acc_name = None
    for account in bdo.accounts:
        for name, id in account.items():
            if id == acc_id:
                acc_name = name
    
    if acc_name == None:
        print("Account not found")
        return None
    
    #   Save existing accs in memory
    if acc_id not in bdo.accounts_objects:
        bdo.accounts_objects[acc_id] = Account(0, acc_id, acc_name)
    account1 = bdo.accounts_objects[acc_id] 

    while True:
        display = """
        1. Deposit
        2. Withdraw
        3. Balance
        4. Transactions
        5. Back
"""
        print(display)

        choice = int(input("Choose: "))

        if choice == 1:
            account1.deposit(float(input("Amount: ")))
        elif choice == 2:
            account1.withdraw(float(input("Amount: ")))
        elif choice == 3:
            account1.display_balance()
        elif choice == 4:
            account1.display_transactions()
        elif choice == 5:
            break
            


main()