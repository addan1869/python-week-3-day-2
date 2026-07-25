class Bank:

    def __init__(self):
        self.__balance = 8000

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdraw Successful")
        else:
            print("Insufficient Balance")

    def display(self):
        print("Balance:", self.__balance)

b1 = Bank()

b1.withdraw(3000)

b1.display()