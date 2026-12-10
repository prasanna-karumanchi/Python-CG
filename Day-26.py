# Types of OOPs
'''There are 4 main pillars of OOPs'''

# 1) Encapsulation:-
'''Wrapping / binding the data(Attributes) with methods to restrict direct access to provide the data security'''
'''---> public - self.x (Inside and Outside of the class)   ---> We can modify the public data
---> protect - self._x (Only for you and your team)   ---> We can modify the protect data
---> private - self.__x (Only Inside the class)   ---> We cannot modify the private data
There are no keywords to access the public, protect or private data'''

# Employee Example
'''class Employee:
    def __init__(self, name, ID, salary, project):
        self.name = name
        self.ID = ID
        self._project = project
        self.__salary = salary
    def emp_datails(self):
        print(f"Employee name is {self.name}, ID is {self.ID} and working on {self._project}")
    def emp_salary(self):
        return self.__salary
employee1 = Employee("Prasanna", 46, 50000, "Yoga Pose Detection")

# We can access and modify - public and private attributes
print(employee1.name)
employee1.name = "Prassu"   # --->Modifying the public data
print(employee1.name)

# print(employee1.ID)   # We can access the public data Inside and Outside the class
# print(employee1._project)   # We can access the protect data outside the class but it is not a preferrable way
# print(employee1.__salary)   # We cannot access the private data so we have to use method name

# We can't access or modify private attribute
print(employee1.emp_salary())
employee1.__salary = 100000   # ---> We cannot modify private data
print(employee1.emp_salary())'''

# Getter and Setter Methods

# Getter Method
'''A Getter method is a method used to retrieve or read the value of a private attribute.'''
# Syntax
'''def get_variable(self):
    return self.__variable'''
# Example
'''class Employee:
    def __init__(self):
        self.__salary = 50000
    def get_salary(self):
        return self.__salary
e = Employee()
print(e.get_salary())'''

# Setter Method
'''A Setter method is a method used to modify or update the value of a private attribute.'''
# Syntax
'''def set_variable(self, value):
    self.__variable = value'''
# Example
'''class Employee:
    def __init__(self):
        self.__salary = 50000
    def get_salary(self):
        return self.__salary
    def set_salary(self, salary):
        self.__salary = salary
e = Employee()
print("Before:", e.get_salary())
e.set_salary(60000)
print("After:", e.get_salary())'''