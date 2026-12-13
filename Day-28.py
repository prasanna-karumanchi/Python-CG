# Polymorphism
'''The word Polymorphism is derived from two Greek words:
- Poly - Many
- Morph - Forms'''

# Definition - one name with many forms
'''Concept of using one method, function or operator into a different forms based on the object or situation.'''

# Types of Polymorphism in Python

# 1. Compile-time Polymorphism (Static Polymorphism)
'''The same operator or method can perform different operations depending on the data.
    - Operator Overloading
    - Method Overloading'''
# 2. Run-time Polymorphism (Dynamic Polymorphism)
'''The method to be executed is decided at runtime based on the object.
    - Method Overriding
    - Duck Typing'''

# Example
'''class Google:
    def employee1(self):
        print("Google employee1")
class Accenture:
    def employee1(self):
        print("Accenture employee1")
e1 = Google()
E1 = Accenture()
e1.employee1()
E1.employee1()'''

# Method Overriding
'''If parent class & child class consists of same method, child class method will overrides the parent class method.'''

# Example
# It is not giving the output of parent class because we have taken the same method for both the classes
'''class Google:
    def employee1(self):
        print("Google employee1")
class Accenture(Google):
    def employee1(self):
        print("Accenture employee1")
# e1 = Google()
E1 = Accenture()
# e1.employee1()
E1.employee1()'''

# To overcome this we have to use class name or super class
# Class name
'''class Google:
    def employee1():
        print("Google employee1")
class Accenture(Google):
    def employee1(self):
        print("Accenture employee1")
E1 = Accenture()
E1.employee1()
Google.employee1()'''

# super() method
'''class Google:
    def employee1(self):
        print("Google employee1")
class Accenture(Google):
    def employee1(self):
        super().employee1()
        print("Accenture employee1")
E1 = Accenture()
E1.employee1()'''

# Duck Typing
'''Duck Typing means Python focuses on what an object can do rather than which class it belongs to.'''

# Syntax
'''class Class1:
    def method_name(self):
        statements
class Class2:
    def method_name(self):
        statements
def function_name(obj):
    obj.method_name()
obj1 = Class1()
obj2 = Class2()
function_name(obj1)
function_name(obj2)'''

# Example
'''class Dog:
    def sound(self):
        print("Dog barks")
class Cat:
    def sound(self):
        print("Cat meows")
class Cow:
    def sound(self):
        print("Cow moos")
def animal_sound(obj):
    obj.sound()
d = Dog()
c = Cat()
co = Cow()
animal_sound(d)
animal_sound(c)
animal_sound(co)'''

# Method Overloading
'''Method overloading means defining multiple methods with the same name but different parameters in the same class.'''

# Python doesn't allow traditional Method Overloading
'''def add1(a, b):
    return a + b
def add1(a, b, c):
    return a + b + c
def add1(a, b, c, d):
    return a + b + c + d
# add(1, 2) and add1(1, 2, 3) can't be allowed
addition = add1(1, 2, 3, 4)
print(addition)'''

# Method Overloading - default argument, variable length arguments
'''def add2(a, b, c = 0, d = 0):
    return a + b + c + d
print(add2(1, 2))
print(add2(1, 2, 3))
print(add2(1, 2, 3, 4))'''

'''def add3(*args):
    return sum(args)
print(add3(10, 20))
print(add3(1, 2, 3, 4))
print(add3(10, 20, 30, 40, 50, 60, 70, 80, 90))
print(add3(2, 5, 7, 9, 9))'''

# Operator Overloading
'''Operator overloading means using the same operator to perform different operations depending on the operands.'''
# + ---> __add__()
'''a = 10
b = 20
print(a + b)
l1 = [10, 20]
l2 = [3, 4, 5]
print(l1 + l2)
s1 = "Python"
s2 = "DSA"
print(s1 + s2)'''

# Example Problems
'''class Google:
    def employee1(self):
        print("Google employee1")
class Accenture:
    def employee1(self):
        print("Accenture employee1")
list_employees = [Google(), Accenture()]
for e in list_employees:
    e.employee1()'''

# Banking_system - (calculate_interest()) - sbi, union, hdfc
'''class Details:
    def __init__(self, p, t, r):
             self.p = p
             self.t = t
             self.r = r
class SBI(Details):
    def calculate_interest(self):
        print((self.p * self.t * self.r) / 100)
        
class Union(Details):
    def calculate_interest(self):
        print((self.p * self.t * self.r) / 100)

class HDFC(Details):
    def calculate_interest(self):
        print((self.p * self.t * self.r) / 100)

Banking_system = [SBI(10, 5, 3), Union(8, 4, 6), HDFC(3, 2, 1)]
for e in Banking_system:
    e.calculate_interest()'''

# Payment_gateway - (make_payment()) - phonepay, gpay, paytm, netbanking
'''class PhonePay:
    def make_payment(self):
        print("Money received on PhonePay")

class GPay:
    def make_payment(self):
        print("Money received on GPay")

class PayTM:
    def make_payment(self):
        print("Money received on PayTM")

class NetBanking:
    def make_payment(self):
        print("Money received on NetBanking")

Payment_gateway = [PhonePay(), GPay(), PayTM(), NetBanking()]
for e in Payment_gateway:
    e.make_payment()'''

# Area calculator - (calculate_area()) - triangle, square, rectangle, rhombus
'''class Triangle:
    def __init__(self, b, h):
        self.b = b
        self.h = h
    def calculate_area(self):
        print(1/2 * self.b * self.h)

class Square:
    def __init__(self, s):
        self.s = s
    def calculate_area(self):
        print(self.s * self.s)

class Rectangle:
    def __init__(self, l, w):
        self.l = l
        self.w = w
    def calculate_area(self):
         print(self.l * self.w)

class Rhombus:
    def __init__(self, d1, d2):
          self.d1 = d1
          self.d2 = d2
    def calculate_area(self):
         print(1/2 * self.d1 * self.d2)

area_calculator = [Triangle(10, 5), Square(4), Rectangle(10, 5), Rhombus(8, 6)]
for e in area_calculator:
     e.calculate_area()'''

# Notification system - (send_notification()) - amazon, meesho, flipcart, myntra
'''class Amazon:
    def send_notification(self):
        print("Your Amazon product was delivered")

class Meesho:
    def send_notification(self):
        print("Your Meesho product was delivered")

class Flipcart:
    def send_notification(self):
        print("Your Flipcart product was delivered")

class Myntra:
    def send_notification(self):
        print("Your Myntra product was delivered")

Notification_system = [Amazon(), Meesho(), Flipcart(), Myntra()]
for e in Notification_system:
    e.send_notification()'''