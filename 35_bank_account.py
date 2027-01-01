class BankAccount:
  def__init__(self):
  self.balance=0 
  def deposit(self,amount):
    if amount>0:
      self.balance+=amount

def withdraw(self,amount):
  if 0<amount<=self.balance:
    self.balance-=amount
  else:
    print"Invalid withdraw")

account=BankAccount()
account.deposit(1000)
account.withdraw(200)
print("Balance:",account.balance)
  
