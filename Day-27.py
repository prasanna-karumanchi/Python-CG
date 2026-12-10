# Inheritance
'''Inheritance is a process in which one class acquires the properties (variables) and methods (functions) of another class.'''

# Types of Inheritance
'''1)Single Inheritance
2)Multiple Inheritance
3)Multi-level Inheritance
4)Hierarchical Inheritance
5)Hybrid Inheritance'''

# Syntax
'''class Parent:
    # Parent class properties and methods
    pass
class Child(Parent):
    # Child class properties and methods
    pass'''

# 1)Single Inheritance
'''Single Inheritance is a type of inheritance in which one child class inherits the properties and methods of only one parent class.'''

# Syntax
'''class Parent:
    pass
class Child(Parent):
    pass'''

# Example
'''class Company:
    company_name = "Codegnan"
    def rules(self):
        print("Work under the company")
class Employee(Company):
    def work(self):
        print("Employee work")
obj = Employee()
obj.work()
obj.rules()'''

# 2)Multiple Inheritance
'''Multiple Inheritance is a type of inheritance in which one child class inherits the properties and methods from two or more parent classes.'''

# Syntax
'''class Parent1:
    pass
class Parent2:
    pass
class Child(Parent1, Parent2):
    pass'''

# Example
'''class Employee1:
    def frontend(self):
        print("Employee1 is working on HTML project")
class Employee2:
    def backend(self):
        print("Employee2 is working on Python project")
class FinalProject(Employee1, Employee2):
    def production(self):
        print("Production Successfully Done")
obj = FinalProject()
obj.frontend()
obj.backend()
obj.production()'''

# 3)Multi-level Inheritance
'''Multilevel Inheritance is a type of inheritance in which a child class inherits from a parent class, and another class inherits from that child class, forming multiple levels of inheritance.'''

# Syntax
'''class GrandFather:
    pass
class Father(GrandFather):
    pass
class Son(Father):
    pass'''

# Example
'''class CEO:
    def Idea(self):
        print("Idea for work")
class Manager(CEO):
    def Assigning_task(self):
        print("Work Implementation")
class Employee(Manager):
    def Work(self):
        print("Doing the task")
obj = Employee()
obj.Idea()
obj.Assigning_task()
obj.Work()'''

# 4)Hierarchical Inheritance
'''Hierarchical Inheritance is a type of inheritance in which two or more child classes inherit the properties and methods from a single parent class.'''

# Syntax
'''class Parent:
    pass
class Child1(Parent):
    pass
class Child2(Parent):
    pass'''

# Example
'''class Company:
    def Rules(self):
        print("Follow the company rules")
class HR(Company):
    def Hiring(self):
        print("Hiring the Employees")
class Development(Company):
    def Building_websites(self):
        print("Developing the Websites")
class Sales(Company):
    def Sales(self):
        print("Doing sales for the company")
obj1 = HR()
obj2 = Development()
obj3 = Sales()

obj1.Rules()
obj1.Hiring()
print()
obj2.Rules()
obj2.Building_websites()
print()
obj3.Rules()
obj3.Sales()
print()'''

# 5)Hybrid Inheritance
'''Hybrid Inheritance is a type of inheritance that combines two or more types of inheritance in a single program.'''

# Syntax
'''class Parent:
    # Parent class properties and methods
    pass
class Child1(Parent):
    # Inherits from Parent
    pass
class Child2(Parent):
    # Inherits from Parent
    pass
class Child3(Child1, Child2):
    # Inherits from both Child1 and Child2
    pass'''

# Example
'''class Student:
    def reading(self):
        print("Student is Reading")
class Employee:
    def work(self):
        print("Doing the work")
class Working_Student(Student, Employee): # Multiple Inheritance
    def project(self):
        print("Doing the project")
class Internship(Working_Student): # Single Inheritance
    def intern(self):
        print("Doing the Internship")
class Full_Time(Internship): # Multi-level Inheritance
    def timing(self):
        print("Full time work")

obj = Full_Time()
obj.reading()
obj.work()
obj.project()
obj.intern()
obj.timing()'''

# MRO - Method Resolution Order
'''MRO is the order in which Python searches for a method or attribute in a class and its parent classes.'''
'''When a child class inherits from multiple parent classes and the same method is available in more than one class, Python follows a specific order to decide which class's method should be executed.'''

# Using Constructor in Single Inheritance
'''class Company:
    def __init__(self, name, location):
        self.name = name
        self.location = location
    def company_details(self):
        print(f"Company Name is {self.name} and it's location is {self.location}")
    def rules(self):
        print("Work under the company")
class Employee(Company):
    def work(self):
        print("Employee work")
obj = Employee("Codegnan", "Hyderabad")
obj.work()
obj.rules()
obj.company_details()'''

# Problem
'''class Bank_Account:
    Account_holder_name,
    Account_number, 
    IFSC_code
class ATM(Bank_Account):
    constructor for Account_holder_name, Account_number, IFSC_code and pin'''

# class Bank_Account:
#     balance = 50000
#     def Account_holder_name(self):
#         print("Account holder")
#     def Account_number(self):
#         print("This is account number")
#     def IFSC_code(self):
#         print("This is IFSC code")
# class ATM(Bank_Account):
#     def __init__(self, Account_holder_name, Account_number, IFSC_code, pin):
#         self.Account_holder_name = Account_holder_name
#         self.Account_number = Account_number
#         self.IFSC_code = IFSC_code
#         self.pin = pin
#     def details(self):
#         print(f"Account holder name is {self.Account_holder_name}, account number is {self.Account_number}, IFSC code is {self.IFSC_code} and pin is {self.pin}")
#     def withdraw(self, amount):
#         self.amount = amount
#         if self.amount < ATM.balance:
#             ATM.balance -= self.amount
#         else:
#             print("Insufficient Funds")
#     def deposit(self, amount):
#         self.amount = amount
#         if self.amount < 0:
#             print("Amount can't be Negative")
#         else:
#             ATM.balance += self.amount
#     def balance_check(self):
#         print(f"Current balance in your account is {ATM.balance}")

# obj = ATM("Prasanna", 123456789012, "UBC01234", 1234)
# obj.details()
# obj.withdraw(5000)
# obj.deposit(3000)
# obj.balance_check()