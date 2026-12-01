# Exception Handling

# Runtime Errors
'''1) ZeroDivisionError
2) ValueError
3) KeyError
4) AttributeError
5) IndexError
6) FileNotFoundError'''

# Syntax Errors
'''Occurs when we miss these
Missing colon(:), Missing Paranthesis(()), Missing Quotation Marks(""), Incorrect Indentation, Invalid Syntax, Unmatched Brackets'''

# Keywords
'''try, except, else, finally'''

# Syntax
'''try:
    error code
except:
    print("Some is present")
else:
    print("No error is there")
finally:
    print("Code is executed")'''

# Simple Example
'''a = int(input("a: "))
b = int(input("b: "))
print(a / b)'''

# Zero division error
'''try:
    a = int(input())
    b = int(input())
    print(a / b)
except:
    print("Code has zero division error")
else:
    print("Code doesn't have any error")
finally:
    print("Code executed")'''

# Zero division error - to directly show division by zero
'''try:
    a = int(input())
    b = int(input())
    print(a / b)
except ZeroDivisionError as e:
    print(e)
    # print("Code has zero division error")
else:
    print("Code doesn't have any error")
finally:
    print("Code executed")'''

# Value error
'''try:
    a = int(input())
    b = int(input())
    print(a / b)
except ZeroDivisionError as e:
    print(e)
    # print("Your code has some error")
except ValueError as e:
    print(e)
else:
    print("Code doesn't have any error")
finally:
    print("Code executed")'''

# Raise keyword
'''def div(x, y):
    if y == 0:
        raise ZeroDivisionError()
    return x / y
# div(3, 0)
# exception handling
try:
    div(10, 0) # error code
except:
    print("Division with Zero")'''

# Custom exception
# if user want to create an exception, we can call it as custom exception
'''class NegativeBalanceError(Exception):
    pass
def withdraw(amount):
    balance = 10000
    if amount < 0:
        raise NegativeBalanceError()
    balance = balance - amount
    return f'{amount} withdrawn, current balance is {balance}'
# withdraw(-500)
try:
    a = withdraw(-300)
    print(a)
except:
    print("Amount is negative")'''

# InvalidAgeError
'''class InvalidAgeError(Exception):
    pass
def vote(age):
    if age < 18:
        raise InvalidAgeError()
    return f'You are eliigible to vote because you are {age}yrs old.'
try:
    a = vote(20)
    print(a)
except:
    print("Age is Invalid")'''

# InvalidPasswordError
'''class InvalidPasswordError(Exception):
    pass
def password(password):
    passwords = [1234, 1666, 9999]
    if password not in passwords:
        raise InvalidPasswordError()
    return f'Your Password {password} is correct'
try:
    a = password(1234)
    print(a)
except InvalidPasswordError:
    print("Wrong Password")'''

# InvalidCredintialsError
'''class InvalidCredintialsError(Exception):
    pass
def login(username, password):
    usernames = ["Prasanna", "Vamsi", "Kavya"]
    passwords = [1234, 5678, 9012]
    if username not in usernames:
        raise InvalidCredintialsError()
    index = usernames.index(username)
    if passwords[index] != password:
        raise InvalidCredintialsError()
    return f'{username} logged in successfully'
username = input("Enter Username: ")
password = int(input("Enter Password: "))
try:
    a = login(username, password)
    print(a)
except:
    print("Invalid Username or Password")'''

# InvalidMarksError
'''class InvalidMarksError(Exception):
    pass
def marks(marks):
    if marks < 24:
        raise InvalidMarksError()
    return f'You are Pass because your marks are {marks}'
try:
    a = marks(33)
    print(a)
except:
    print("Marks are Invalid to pass")'''

# OutOfStockError
'''class OutOfStockError(Exception):
    pass
def out_of_stock(stock):
    if stock == 0:
        raise OutOfStockError()
    return f'Todays item stock is {stock}'
try:
    a = out_of_stock(25)
    print(a)
except:
    print("Item is Out Of Stock")'''

# InvalidTemperatureError
'''class InvalidTemperatureError(Exception):
    pass
def temperature(temp):
    if temp < 18:
        raise InvalidTemperatureError()
    return f'{temp}C is good Temperature'
try:
    a = temperature(30)
    print(a)
except:
    print("Temperature is Invalid")'''