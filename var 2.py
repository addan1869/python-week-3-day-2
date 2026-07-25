class Student:

    school = "Air University"

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)
        print("School:", Student.school)

s1 = Student("Ali")
s2 = Student("Ahmed")

s1.display()
print()
s2.display()