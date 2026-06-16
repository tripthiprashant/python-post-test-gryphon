class BankAccount:
  __balance=10000
  def Deposit(self,amount):
    self.__balance+=amount
    print(f"total balance :{self.__balance}")

  def Withdraw(self,amount):
    if amount>self.__balance:
      print("INSUFFICIENT")
    else:
      self.__balance-=amount 
      print("DEDUCT")
  
  def get_balance(self):
    print(f"current balance :{self.__balance}")

# object
obj1=BankAccount()
obj1.Deposit(5000)
obj1.Withdraw(1000)
obj1.get_balance()

obj2=BankAccount()
obj2.Deposit(500)
obj2.Withdraw(10000)
obj2.get_balance()
