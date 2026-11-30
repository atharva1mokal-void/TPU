class Bank:

  def __init__(self, account_number, balance):
    self.__account_number = account_number  
    self.__balance = balance  

  def deposit(self, amount):
    self.__balance += amount

  def get_balance(self):
    return self.__balance


# Usage
account = Bank("123456789", 5000)
account.deposit(1000)
print(account.get_balance())  