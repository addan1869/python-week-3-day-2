class Employee:

    company = "ABC Company"

    def __init__(self, name):
        self.name = name

Employee.company = "XYZ Company"

e1 = Employee("Ali")
e2 = Employee("Ahmed")

print(e1.company)
print(e2.company)