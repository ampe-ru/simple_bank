# Banking System Program

class Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.balance}")
        elif amount > self.balance:
            print("Insufficient funds")
        else:
            print("Invalid withdrawal amount")

class BankingSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, initial_balance=0):
        if account_number in self.accounts:
            print(f"Account {account_number} already exists")
        elif initial_balance < 0:
            print("Initial balance cannot be negative")
        else:
            self.accounts[account_number] = Account(account_number, initial_balance)

    def deposit(self, account_number, amount):
        if account_number in self.accounts:
            self.accounts[account_number].deposit(amount)
        else:
            print(f"Account {account_number} does not exist")

    def withdraw(self, account_number, amount):
        if account_number in self.accounts:
            self.accounts[account_number].withdraw(amount)
        else:
            print(f"Account {account_number} does not exist")

    def get_balance(self, account_number):
        if account_number in self.accounts:
            return self.accounts[account_number].balance
        else:
            print(f"Account {account_number} does not exist")

    def list_accounts(self):
        for account_number, account in self.accounts.items():
            print(f"Account Number: {account_number}")
            print(f"Balance: ${account.balance}")

    def transfer(self, from_account_number, to_account_number, amount):
        if from_account_number in self.accounts:
            source_balance = self.accounts[from_account_number].balance
            if amount > 0:
                self.accounts[from_account_number].withdraw(amount)
                self.accounts[to_account_number].deposit(amount)
                print(f"Transferred ${amount} to {to_account_number}. Remaining balance: ${self.accounts[from_account_number].balance}")
            else:
                print("Invalid transfer amount")
        elif from_account_number not in self.accounts:
            print(f"Account {from_account_number} does not exist")
        elif to_account_number not in self.accounts:
            print(f"Account {to_account_number} does not exist")

def main():
    banking_system = BankingSystem()

    while True:
        print("\nBanking System Menu:")
        print("1. Create account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Get balance")
        print("5. List accounts")
        print("6. Transfer funds")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            account_number = input("Enter account number: ")
            initial_balance = float(input("Initial balance (default is 0): "))
            banking_system.create_account(account_number, initial_balance)
        elif choice == "2":
            account_number = input("Enter account number: ")
            amount = float(input("Amount to deposit: $"))
            banking_system.deposit(account_number, amount)
        elif choice == "3":
            account_number = input("Enter account number: ")
            amount = float(input("Amount to withdraw: $"))
            banking_system.withdraw(account_number, amount)
        elif choice == "4":
            account_number = input("Enter account number: ")
            balance = banking_system.get_balance(account_number)
            print(f"Balance: ${balance}")
        elif choice == "5":
            banking_system.list_accounts()
        elif choice == "6":
            from_account_number = input("Enter source account number: ")
            to_account_number = input("Enter destination account number: ")
            amount = float(input("Amount to transfer: $"))
            banking_system.transfer(from_account_number, to_account_number, amount)
        elif choice == "7":
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
