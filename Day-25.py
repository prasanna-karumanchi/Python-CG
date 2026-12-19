# OOPs - Object-Oriented Programming System

# Why OOPs?
'''1) Code reusability
2) Reduce the code duplication
3) Code reducibility'''

# Class and Objects
# Class - A class is a blueprint or template used to create objects.
# syntax
'''class class_name:
    Attributes
    methods'''
# Object - An object is an instance of a class.
# syntax
'''object_name = class_name()'''

# Creating Multiple Objects
'''A single class can create multiple objects.
Each object can have its own instance attributes.
Objects can access common class attributes.'''
 
# Example
# Student
'''class PFS71:
    python_trainer = "Nandini" #Attribute
    def attend_class(self):
        print("Attend the class")
    def exam(self):
        print("Writing the exam")
    def mock_interviews(self):
        print("Attending mock interviews")
student1 = PFS71()
print(student1.python_trainer)
student1.mock_interviews()
student1.attend_class()
student1.exam()'''

# Attributes
'''Attributes are variables that store the data or properties of an object or class.'''
# Types of Attributes
'''1) Class Attribute - shared by all objects
Accessed using the class name or object name.
2) Instance Attribute - belongs to a specific object
Usually declared using self inside methods.'''

# Methods
'''Methods are functions defined inside a class that represent the behaviour or actions of objects.'''
# Types of Methods in a class
'''Instance Method → works on object (needs self).
Class Method → works on class (uses @classmethod and cls).
Static Method → utility function (uses @staticmethod, no self or cls)'''

#  Constructor
'''__init__() is a special method that is automatically called when an object is created. It initializes the object's attributes.'''

# self
'''self is a reference to the current object of a class.
It is not a keyword; it is a naming convention.'''

# Employee

# 1) class attribute - constant
'''class emp:
    emp_name = "Prasanna"
    emp_id = 4646
    def login(self):
        print("Login successfull")
    def meetings(self):
        print("Meeting has been scheduled")
    def work(self):
        print("Wok has completed")
employee1 = emp()
print(employee1.emp_name)
print(employee1.emp_id)
employee1.login()
employee1.meetings()
employee1.work()'''

# 2) Instance attribute - change from object to object
'''class emp:
    emp_name = "Prasanna"
    emp_id = 4646
    # constructor
    def __init__(self, emp_name, emp_id, emp_meetings):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.emp_meetings = emp_meetings
    def emp_details(self):
        print(f"Employee name is {self.emp_name}, id is {self.emp_id} and meetings attended is {self.emp_meetings}")
    def login(self):
        print("Login successfull")
    def meetings(self):
        print("Meeting has been scheduled")
    def work(self):
        print("Wok has completed")
employee1 = emp("Prasanna", 46, 3)
employee2 = emp("Muskan", 48, 2)
print(employee1.emp_name)
print(employee1.emp_id)
employee1.login()
employee1.meetings()
employee1.work()
employee1.emp_details()
print()
employee2.emp_details()'''

# Company
'''class company:
    company_name = "Accenture"
    company_location = "Hyderabad"
    def __init__(self, emp_name, emp_id, emp_salary):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.emp_salary = emp_salary
    def emp_details(self):
        print(f"Employee name is {self.emp_name}, employee id is {self.emp_id} and employee salary is{self.emp_salary}")
employee1 = company("Prasanna", 46, 50000)
employee2 = company("Muskan", 48, 45000)
print(employee1.emp_name)
print(employee1.company_name)
print(employee1.company_location)
print(employee2.emp_name)
print(employee2.company_name)
print(employee2.company_location)
employee1.emp_details()
print()
employee2.emp_details()'''

# Instance Method
'''class PFS71:
    python_trainer = "Nandini" # class attribute
    @classmethod
    def placements(instance):  # When we are using @classmethod we should have to use instance
        print("Placements")
    @staticmethod
    def drive():
        print("Conducting Drive")
    # Constructor
    # instance methods
    def __init__(instance, std_name, std_id, std_marks):
        # instance attributes
        instance.std_name = std_name
        instance.std_id = std_id
        instance.std_marks = std_marks
    def std_details(instance):
        print(f"Student name is {instance.std_name}, id is {instance.std_id} and marks are {instance.std_marks}")
    def attend_class(instance):
        print("Attend the class")
    def exam(instance):
        print("Writing the exam")
    def mock_interviews(instance):
        print("Attending mock interviews")
student1 = PFS71("Prasanna", 46, 95)
student2 = PFS71("Muskan", 48, 80)
print(PFS71.python_trainer)
student1.mock_interviews()
student1.attend_class()
student1.exam()
student1.std_details()
student2.std_details()
PFS71.placements()
PFS71.drive()'''

# ATM
'''# balance = 50000   # global variable
class ATM:
    balance = 50000   # class attribute
    def __init__(self, card_no, pin):
        self.card_no = card_no
        self.pin = pin
        # self.balance = 100000   # instance attribute
    def withdraw(self, amount):
        self.amount = amount
        # global balance
        if self.amount < ATM.balance:
            ATM.balance -= self.amount
            # balance -= self.amount
        else:
            print("Insufficient Funds")
    def deposit(self, amount):
        self.amount = amount
        # global balance
        if self.amount < 0:
            print("Amount can't be Negative")
        else:
            ATM.balance += self.amount
    def balance_check(self):
        print(f"Current balance in your account is {ATM.balance}")
user1 = ATM(123456789012, 1666)
user1.withdraw(5000)
user1.balance_check()
user1.deposit(2000)
user1.balance_check()'''

# class attribute

'''class calculator:
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    def addition():
        return calculator.x+calculator.y
    def subtraction():
        return abs(calculator.x - calculator.y)
    def multiplication():
        return calculator.x * calculator.y
    def division():
        if calculator.y == 0:
            print("Division with zero can't be possible")
        else:
            return calculator.x / calculator.y
c = calculator
print(c.x, c.y)
a = c.addition()
print("Addition value is", a)
s = c.subtraction()
print("Subtraction value is", s)
m = c.multiplication()
print("Multiplication value is", m)
d = c.division()
print("Division value is", d)'''

# Instance Attribute

'''class calculator:
    def __init__(self, x, y):
        # instance attributes
        self.x = x
        self.y = y
    def addition(self):
        return self.x + self.y
    def subtraction(self):
        return abs(self.x - self.y)
    def multiplication(self):
        return self.x * self.y
    def division(self):
        if self.y == 0:
            print("Division with zero can't be possible")
        else:
            return self.x / self.y
c = calculator(10, 20)
print(c.x, c.y)
a = c.addition()
print("Addition value is", a)
s = c.subtraction()
print("Subtraction value is", s)
m = c.multiplication()
print("Multiplication value is", m)
d = c.division()
print("Division value is", d)'''

# global method

'''x = int(input("Enter x: "))
y = int(input("Enter y: "))
class calculator:
    # global method - we can use this when we use self
    def addition():
        return x + y
    def subtraction():
        return abs(x - y)
    def multiplication():
        return x * y
    def division():
        if y == 0:
            print("Division with zero can't be possible")
        else:
            return x / y
c = calculator
a = c.addition()
print("Addition value is", a)
s = c.subtraction()
print("Subtraction value is", s)
m = c.multiplication()
print("Multiplication value is", m)
d = c.division()
print("Division value is", d)'''
