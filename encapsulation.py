class BankAccount:
    def __init__(self, name, balance):
        self.name = name         
        self.__balance = balance  

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance

acc1 = BankAccount("Arun", 1000)
acc1.deposit(500)
acc1.withdraw(300)
print("Balance:", acc1.get_balance())