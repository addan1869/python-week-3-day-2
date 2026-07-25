class Student:

    school = "Air University"

    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def display(self):
        print("Name:", self.name)
        print("Roll:", self.roll)
        print("School:", Student.school)
s1 = Student("Ali", 101)
s2 = Student("Ahmed", 102)
s1.display()
print()
s2.display()