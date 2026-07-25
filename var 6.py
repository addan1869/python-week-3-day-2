class Student:

    total_students = 0

    def __init__(self, name):
        self.name = name
        Student.total_students += 1

    def display(self):
        print("Student:", self.name)
s1 = Student("Ali")
s2 = Student("Ahmed")
s3 = Student("Sara")
s1.display()
s2.display()
s3.display()
print("Total Students:", Student.total_students)