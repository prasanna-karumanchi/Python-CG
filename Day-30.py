# Library management
# Online shopping management
# Hospital Management System
# Food delivery Application
# Vehicle rental System
# Movie Ticket Booking

# OOPs Project

# Food delivery Application
# classes             
#  - Restuarants 
#    ---> Attributes - restuarant_name, address, menu(dict)(biryani, starter, cooldrink){'biryani' : 300}, timings
#    ---> Methods - take_order(), assigning_order_to_Delivery_agent(), get_payments(), prepare_food()
#  - Customers
#    ---> Attributes - customer_name, customer_mobile_number, location, orders - {'biryani' : 2} - quantity
#    ---> Methods - place_order(), pay(), receive_order()
#  - Orders
#         inheritance(customers, restuarants, payments)
#    ---> Attributes - order_id, count_of_orders
#    ---> Methods - list_of_orders()
#  - Delivery agents
#         inheritance(customers, restuarants)
#    ---> Attributes - delivery_Agent_name or DA_name, delivery_Agent_mobile_number 
#    ---> Methods - delivery(), pick_item()
#  - Payments
#    ---> Attributes - payment_id, payment_date_time, payment_mode, invoice_id
#    ---> Methods - pay_cost()

# class Restuarants:
#     def __init__(self, restuarant_name, address, menu, timings):
#         self.restuarant_name = restuarant_name
#         self.address = address
#         self.menu = menu
#         self.timings = timings
#     def restuarant_details(self):
#         print(f"Restaurant name is {self.restuarant_name}, address is {self.address}, the available menu is {self.menu} and the available timings are {self.timings}")
#     def take_order(self):
#         print("Order is taken")
#     def assigning_order_to_Delivery_agent(self):
#         print("Order is assigned to delivery agent")
#     def get_payments(self):
#         print("Restuarant Payments")
#     def prepare_food(self):
#         print("The food is preparing")
# class Customers:
#     def __init__(self, customer_name, customer_mobile_number, location, orders, quantity):
#         self.customer_name = customer_name
#         self.customer_mobile_number = customer_mobile_number
#         self.location = location
#         self.orders = orders
#         self.quantity = quantity
#     def customer_details(self):
#         print(f"Customer name is {self.customer_name}, mobile number is {self.customer_mobile_number}, location is {self.location}, no.of orders are {self.orders} and the quantity of orders is {self.quantity}")
#     def place_order(self):
#         print("Order is placed")
#     def pay(self):
#         print("Customers Payments")
#     def receive_order(self):
#         print("Customers receive orders")
# class Orders(Customers, Restuarants):
#     def __init__(self, order_id, count_of_orders):
#         self.order_id = order_id
#         self.count_of_orders = count_of_orders
#     def list_of_orders(self):
#         print("List of orders")
# class Delivery_Agents(Customers, Restuarants):
#     def __init__(self, DA_name, DA_mobile_number):
#         self.DA_name = DA_name
#         self.DA_mobile_number = DA_mobile_number
#     def delivery(self):
#         print("Delivery agents deliver the items to the customers")
#     def pick_item(self):
#         print("Delivery agents pick the items from the restaurants")
# class Payments:
#     def __init__(self, payment_id, payment_date_time, payment_mode, invoice_id):
#         self.payment_id = payment_id
#         self.payment_date_time = payment_date_time
#         self.payment_mode = payment_mode
#         self.invoice_id = invoice_id
#     def payment_details(self):
#         print(f"Payment ID is {self.payment_id}, Payment date and time is {self.payment_date_time}, the mode of the payment is {self.payment_mode} and invoice of the payment is {self.invoice_id}")
#     def pay_cost(self):
#         print("All payments done here")
# R = Restuarants("Godavari Ruchulu", "Madhapur", {"biryani" : 300, "starter" : 150, "cool drink" : 30}, "11PM to 3PM")
# R.restuarant_details()




# class Book:
#     def __init__(self,book_id,title,author,category):
#         self.book_id = book_id
#         self.title = title
#         self.author = author
#         self.category = category
#         self.available = True

#     def display_books(self):
#         status = "available" if self.available else "Issued"
#         print("Book ID:",self.book_id)
#         print("Title:",self.title)
#         print("Author",self.author)
#         print("Category:",self.category)
#         print("status:",status)
#     def issue_book(self):
#         if self.available:
#             self.available = False
#             return True
#         return False
#     def return_book(self):
#         if not self.available:
#             self.available = True
#             return True
#         return False



# class Member:
#     def __init__(self, member_id, name, email):
#         self.member_id = member_id
#         self.name = name
#         self.email = email
#         self.borrowed_books = []
#     def display_members(self):
#         print("Member ID:",self.member_id)
#         print("Member nama:",self.name)
#         print("Member email:",self.email)
#         print("Borrowed books")
#         if len(self.borrowed_books)==0:
#             print("No books borrowed")
#         else:
#             for book in self.borrowed_books:
#                 print(self.title)
#     def borrow_book(self,book):
#         self.borrowed_books.append(book)
#     def return_book(self,book):
#         if book in self.borrowed_book:
#             self.borrowed_book.remove(book)
#             return True
#         return False



# class Library:
#     def __init__(self,name):
#         self.name = name
#         self.books = []
#         self.members = []
#     def add_book(self,book):
#         self.books.append(book)
#         print("Book added successfully")
#     def display_books(self):
#         if len(self.books)==0:
#             print("No books available")
#             return
#         for book in self.books:
#             book.display_books()
#     def search_book(self,keyword):
#         found = False
#         for book in self.books:
#             if (keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower()):
#                 book.display_book()
#                 found = True
#         if not found:
#             print("Book not found/available")
#     def add_member(self,member):
#         self.members.append(member)
#         print("member added successfully")
#     def display_members(self):
#         if len(self.members)==0:
#             print("No members available")
#             return
#         for member in self.members:
#             member.display_members()
#     def issue_book(self,book_id,member_id):
#         book = None
#         member = None
#         for b in self.books:
#             if b.book_id==book_id:
#                 book = b
#                 break
#         for m in self.members:
#             if m.member_id == member_id:
#                 member = m
#                 break
#         if book is None:
#             print("Book not Found")
#             return
#         if member is None:
#             print("member not found")
#             return
#         if book.issue_book():
#             member.borrow_book(book)
#             print("book issued successfully")
#         else:
#             print("book is already issued")
#     def return_book(self,book_id,member_id):
#             book = None
#             member = None
#             for b in self.books:
#                 if b.book_id==book_id:
#                     book = b
#                     break
#             for m in self.members:
#                 if m.member_id == member_id:
#                     member = m
#                     break
#             if book is None:
#                 print("Book not Found")
#                 return
#             if member is None:
#                 print("member not found")
#                 return
#             if member.return_book(book):
#                 book.return_book(book)
#                 print("book returned successfully")
#             else:
#                 print("this member has not borrowed this book")


# library = Library("central Library")
# book1 = Book(101,"Python","Guido","Programming")
# book2 = Book(102,"Biography","APJ","Auto-biography")
# library.add_book(book1)
# library.add_book(book2)

# member1 = Member(1,"Nandini","nandiniyannagiri@gmail.com")
# library.add_member(member1)

# print(library.display_books())
# print(library.display_members())



# Get the list of even numbers from the function by using the input n -> 10
# def even_numbers(n):
#     l = []
#     for i in range(1, n + 1):
#         if i % 2 == 0:
#             l.append(i)
#     return l
# e = even_numbers(10)
# print(e)
# # Using empty list
# def even_numbers(n, l):
#     for i in range(1, n + 1):
#         if i % 2 == 0:
#             l.append(i)
#     return l
# e = even_numbers(10, [])
# print(e)

# Addition of 3 multiples
# def multiple3(n):
#     if n == 3:
#         return 3
#     if n % 3 == 0:
#         return n + multiple3(n - 3)
#     # else:
#     return multiple3(n - 1)
# m = multiple3(10)
# print(m)

# Printing the squares using recursion
# def sqr_list(lst):
#     if len(lst) == 1:
#         return [lst[0] * lst[0]]
#     return [lst[0] * lst[0]] + sqr_list(lst[1:])
# nums = [1, 2, 3, 4, 5]
# res = sqr_list(nums)
# print(res)


# Count the no.of vowels and consonants in your name - strings and return those from a function in the form of dictionary

# name = input("Enter name: ")
# n = name.replace(" ", "")
# vowels_count = 0
# consonants_count = 0
# for i in range(len(n)):
#     if n[i] in "AEIOUaeiou":
#         vowels_count += 1
#     else:
#         consonants_count += 1
# d = {"Vowels" : vowels_count, "Consonants" : consonants_count}
# print(d)


# def name(n):
#     n = n.replace(" ", "")
#     vowels_count = 0
#     consonants_count = 0
#     for i in n:
#         if i in "AEIOUaeiou":
#             vowels_count += 1
#         else:
#             consonants_count += 1
#     d = {"Vowels" : vowels_count, "Consonants" : consonants_count}
#     # print(d)
#     return d
# n = name("Prasanna Karumanchi")
# print(n)




# Oops Concept
# class class_name:
#     def __init__(self, subject, Class):
#         self.subject = subject
#         self.Class = Class
#     def details(self):
#         print(self.subject, self.Class, self.data)
#     # def method1(self):
#     #     print(self)
#     #     print("method")
#     # def method2(self):
#     #     self.method1()
#     def method3(self, data):
#         self.data = data
#         return data
# # Driver code
# S = input()
# C = input()
# # Object creation
# # object_name = class_name("Python", "class")
# object_name = class_name(S, C)
# # print(object_name)
# # object_name.method1()
# # print()
# # object_name.method2()
# print(object_name.method3(10))
# object_name.details()

# class Employee:
#     def __init__(self, name, id, project, salary):
#         self.eName = name # public
#         self.eId = id
#         self._eProject = project # protect
#         self.__eSalary = salary # private
#     def emp_details(self):
#         print(self.eName, self.eId, self._eProject)
#     def emp_salary(self):
#         print(self.__eSalary)
# # input
# Name = input("Enter emp Name: ")
# ID = int(input("Enter emp ID: "))
# Project = input("Enter emp Project: ")
# Salary = int(input("Enter emp Salary: "))
# # object creation
# emp1 = Employee(Name, ID, Project, Salary)
# emp1.emp_details()
# emp1.emp_salary()