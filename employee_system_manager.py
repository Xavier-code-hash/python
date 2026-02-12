class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display_details(self):
            return f"Employee's name {self.name} and salary {self.salary} "
class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
    def display_details(self):
        return f"Employee's name {self.name} and department {self.department} "
class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
    def display_details(self):
        return f"Employee's name {self.name} and programming language {self.programming_language} "

manager = Manager(name='June', salary=20000, department='Developer')
manager1 = Manager(name='John', salary=20000, department='Developer')
print(manager.display_details())
print(manager1.display_details())
developer = Developer(name='Raj', salary=200000, programming_language='Python')
print(developer.display_details())
employee = Employee(name='Sikandar', salary=20000)
print(employee.display_details())