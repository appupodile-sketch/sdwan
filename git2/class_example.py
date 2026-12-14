class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


# Create object
s1 = Student("Rahul", 20)

# Call method
s1.display()