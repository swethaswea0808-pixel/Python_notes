class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            raise ValueError("Invalid amount or insufficient balance.")
        self._balance -= amount

    def show_balance(self):
        print(f"{self.owner}: Rs. {self._balance:.2f}")

account = BankAccount("Asha", 1000)
account.deposit(500)
account.withdraw(200)
account.show_balance()
