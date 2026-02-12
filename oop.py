# Create a class
class Student(object):
    # create a constructor - a function
    def __init__(self, name, course, age):
        self.name = name
        self.course = course
        self.age = age

        # method - normal function linked to the constructor
    def introduction(self):
        return f'My name is {self.name} and my course is {self.course} and my age is {self.age}'

# create object

student1 = Student('June Sharma', "Fullstack Development", 17)
student2 = Student('Jane Sharma', "Data Science", 56)

# call method
print(student1.introduction())
print(student2.introduction())