class Student:
    def __init__(self,name,age,roll_no,marks):
        self.name = name
        self.age = age
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        print("Student Name:",self.name)
        print("Age:",self.age)
        print("Roll Number:",self.roll_no)
        print("Marks:",self.marks)

    def check_result(self):
        if self.marks >=40:
            print("Result: Passed")
        else:
            print("Result: Failed")

s1 = Student("Alex", 18, 101, 85)
s2 = Student("Sarah", 19, 102, 35)
s3 = Student("John", 18, 103, 75)

s1.display_details()
s1.check_result()

print("------------")

s2.display_details()
s2.check_result()

print("------------")

s3.display_details()
s3.check_result()

print("------------")