from abc import ABC,abstractmethod
class Payment:
  @abstractmethod
  def pay(self):
    pass
  
  @abstractmethod
  def receipt(self):
    pass

class Gpay(Payment):

  def pay(self):
    print("payment completed")
  def receipt(self):
    print("receipt is generated")

class CreditCard(Payment):

  def pay(self):
    print("payment completed")
  def receipt(self):
    print("receipt is generated")

Cd=CreditCard()
Cd.pay()
Cd.receipt()
print()
Gp=Gpay()
Gp.pay()
Gp.receipt()