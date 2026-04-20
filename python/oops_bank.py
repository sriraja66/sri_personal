class bank_Account():
    def __init__(self, name: str, balance: int):
        self.name = name
        self.balance = balance

    def withdraw(self, amount: int):
        if self.balance >= amount:
            self.balance -= amount
            print(self.balance)
        else:
            print("Insufficient balance")
    def deposit (self,amount:int ):
        self.balance = self.balance + amount
        print(self.balance)
    def check_balance (self,name):
        print(self.balance)

    def bonus (self,to_account_name:object,amount:int):
        if self.balance < amount:
            print("you have insufficient balance")
        else:
            self.balance = self.balance - amount
            to_account_name.deposit(amount)
        print(to_account_name.balance)

class user_password(bank_Account):
        def __int__(self,name,balance,password,email_id):
            super().__init__(self,name,balance,password,email_id)
        def user_password (self,password,email_id):
            if self.password == password and email_id:
                print("your Password is correct")
            else:
                print("your Password and email is not match  try again")

customer1 = bank_Account("sri", 1000)
# customer2 = bank_Account("raja",50000)
# customer1.withdraw(200)
# customer1.deposit(2000)
# customer2.check_balance("sri")
# customer1.bonus(customer2,500)
customer1.check_user_password("sriraja1234", "sriraja@gmail.com")