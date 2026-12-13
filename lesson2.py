class Bank:
    def __init__(self,name,initial_balance):
        self.name = name
        self.initial_balance = initial_balance

    def display_balance(self):
        print("Bank_name:", self.name)
        print("Bank_balance:", self.initial_balance)

    def deposit(self,amount):
        if amount > 0:
            self.initial_balance += amount
            print("Amount deposited:",amount)
        else:
            print("Invalid deposit amount!")
    def withdraw(self, amount):
        if amount <=0:
            print("Invalid withdrawal amount!")
        elif amount > self.initial_balance:
            print("Insufficient balance!")
        else:
            self.initial_balance -= amount
            print("Amount withdrawn:", amount)

b1 = Bank("Alexandre", 96)
b2 = Bank("Tala",100 )

b1.display_balance()
b1.deposit(50)
b1.withdraw(35)
b1.display_balance()

print("-------------")

b2.display_balance()
b2.deposit(35)
b2.withdraw(50)
b2.display_balance()

print("-------------")