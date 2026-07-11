class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def display(self):
        print("Student Name:", self.name)
        print("Marks:", self.__marks)

    def update_marks(self, new_marks):
        self.__marks = new_marks

s1 = Student("Saniya", 85)

print("Before Update:")
s1.display()

s1.update_marks(92)

print("\nAfter Update:")
s1.display()

print("\nMarks Updated Successfully!")
