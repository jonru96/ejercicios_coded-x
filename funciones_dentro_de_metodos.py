class BankAccount:
    def __init__(self, first_name, last_name, account_id, account_type, pin, balance):
        self.first_name = first_name
        self.last_name = last_name
        self.account_id = account_id
        self.account_type = account_type
        self.pin = pin
        self.balance = balance
    def deposit(self):
        amount = float(input("Enter the amount to deposit: "))
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")
    def withdraw(self):
        amount = float(input("Enter the amount to withdraw: "))
        self.balance -= amount
        print(f'Withdrew {amount}. New balance: {self.balance}')
    def display_balance(self):
        print(f"Account balance: {self.balance}")

cuenta = BankAccount("Ana", "García", 12345, "ahorros", 1234, 1000)

cuenta.deposit()
cuenta.withdraw()
cuenta.display_balance()

#esta es más sencilla
class BankAccount:
  def __init__(self, first_name, last_name, account_id, account_type, pin, balance):
    self.first_name = first_name
    self.last_name = last_name
    self.account_id = account_id
    self.account_type = account_type
    self.pin = pin
    self.balance = balance
  
  def deposit(self, amount):
    self.balance = self.balance + amount
    return self.balance

  def withdraw(self, amount):
    self.balance = self.balance - amount
    return self.balance

  def display_balance(self):
    print(f"${self.balance}")

checking_account = BankAccount("Jane", "Doe", 13243546, "checking", 0000, 250.00)

checking_account.deposit(100)

checking_account.display_balance()

checking_account.withdraw(50)

checking_account.display_balance()