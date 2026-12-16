class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student name : ", self.name)
        print("student age : ", self.age)

#s1 = Student("Rahul", 20)
#s1.display()

class Details(Student):
    def show(self):
        self.display()


s1 = Details("Rahul", 20)
s1.show()










"""# Parent class
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


# Child class
class Details(Student):
    def show(self):
        print("Student Details")
        self.display()


# Create object
s1 = Details("Rahul", 20)

# Call method
s1.show()"""