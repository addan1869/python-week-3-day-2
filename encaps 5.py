class Employee:

    def __init__(self):
        self.__salary = 30000

    def increase_salary(self):
        self.__salary += 5000

    def display(self):
        print("Salary:", self.__salary)

e1 = Employee()

e1.increase_salary()

e1.display()