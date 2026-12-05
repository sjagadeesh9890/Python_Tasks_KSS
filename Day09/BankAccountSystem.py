# A bank wants to manage customer accounts. Create a BankAccount class with a constructor to initialize account number and balance. Implement methods to deposit, withdraw, and display balance.
class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
            return
        if amount > self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount

    def display_balance(self):
        print(f"Account {self.account_number} | Balance {self.balance:,}")


account = BankAccount("A101", 10000)
account.deposit(500)
account.withdraw(300)
account.withdraw(2000)
account.display_balance()
