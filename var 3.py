class Employee:

    def __init__(self, name):
        self.name = name

e1 = Employee("Ali")
e2 = Employee("Ahmed")

e1.name = "Sara"

print("Employee 1:", e1.name)
print("Employee 2:", e2.name)