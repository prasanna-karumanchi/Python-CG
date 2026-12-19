# Abstraction
'''Concept of hiding the implementation, showing only the essential features.'''
'''It will concentrates on what needs to be done instead of how it will be done.'''

# How to achieve Abstraction in Python?
'''In Python, abstraction is achieved using:
1. Abstract Classes
2. Abstract Methods'''

'''Python provides the abc module to implement abstraction.
abc stands for Abstract Base Class.'''

# To implement abstraction, we use:
'''- ABC – Abstract Base Class.
- @abstractmethod – Decorator used to declare an abstract method.'''

# Syntax
'''from abc import ABC, abstractmethod
class ClassName(ABC):
    @abstractmethod
    def method_name(self):
        pass
class ChildClass(ClassName):
    def method_name(self):
        # Implementation
        pass
obj = ChildClass()'''

# Example
'''from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area_calculation(self):
        # Hiding the Implementation
        pass
    @abstractmethod
    def perimeter_calculation(self):
        pass
class Rectangle(Shape):
    def __init__(self, l, b):
        self.l = l
        self.b = b
    def area_calculation(self):
        return self.l * self.b
    def perimeter_calculation(self):
        return 2 * (self.l + self.b)
class Square(Shape):
    def __init__(self, s):
        self.s = s
    def area_calculation(self):
        return self.s * self.s
    def perimeter_calculation(self):
        return 4 * (self.s)
r = Rectangle(10, 4)
area = r.area_calculation()
perimeter = r.perimeter_calculation()
print(f"Area of rectangle is {area} and Perimeter of rectangle is {perimeter}")
print()
s = Square(10)
area = s.area_calculation()
perimeter = s.perimeter_calculation()
print(f"Area of square is {area} and Perimeter of square is {perimeter}")'''
# We should have to implement the methods which are taken in the abstract method
# And we can also implement the methods which are not taken in the abstract method.

# Example
'''from abc import ABC, abstractmethod
class SocialMedia(ABC):
    @abstractmethod
    def messages(self):
        pass
    @abstractmethod
    def calls(self):
        pass
    @abstractmethod
    def status(self):
        pass
    @abstractmethod
    def settings(self):
        pass
class WhatsApp(SocialMedia):
    def messages(self):
        return "Messages are sent in WhatsApp"
    def calls(self):
        return "Calls can be possible in WhatsApp"
    def status(Self):
        return "Status is available in WhatsApp"
    def settings(self):
        return "There is settings option in WhatsApp"
    def contacts(self):
        return "Contacts is only available in WhatsApp"
    def payment(self):
        return "Payment is done by WhatsApp"
    def communities(self):
        return "Communities are in WhatsApp"
class InstaGram(SocialMedia):
    def messages(self):
        return "Messages are sent in InstaGram"
    def calls(self):
        return "Calls can be possible in InstaGram"
    def status(self):
        return "Status is available in InstaGram"
    def settings(self):
        return "There is settings option in InstaGram"
    def reels(self):
        return "Reels are available in InstaGram"
    def posts(self):
        return "We can post in InstaGram"
    def followers(self):
        return "Followers are seen in InstaGram"
W = WhatsApp()
print(W.messages())
print(W.calls())
print(W.status())
print(W.settings())
print(W.contacts())
print(W.payment())
print(W.communities())
print()
I = InstaGram()
print(I.messages())
print(I.calls())
print(I.status())
print(I.settings())
print(I.reels())
print(I.posts())
print(I.followers())'''
