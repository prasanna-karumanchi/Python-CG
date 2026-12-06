# File Handling

# Creating the file
'''file = open("students.txt", "w")
# Writing data to the file
file.write("Hi students")'''

# Reading the file
'''file = open("students.txt", "r")
data = file.read()
print(data)
file.close()'''

# Writing the new file
# Again we are writing the data which means, previous data will be override/erase and new data will be added
# file = open("students.txt", "w")
# file_data = '''hello students 
#             how are you'''
# file.write(file_data)
# file.close()
# # Reading the file
# file = open("students.txt", "r")
# data = file.read()
# print(data)
# file.close()

# Appending the file
# To prevent data loss, we need to open the file in append mode - "a"
'''file = open("students.txt", "a")
new_data = "welcome to python programming"
file.write(new_data)
# Reading the data from the file
file = open("students.txt", "r")
print(file.read())
file.close()'''

# file = open("students.txt", "a")
# new_data = '''\nI can do
# I will definitely achieve this
# I am the best'''
# file.write(new_data)
# file.close()
# # Reading the data from the file
# file = open("students.txt", "r")
# data = file.read()
# print(data)
# file.close()

# read(Size)
# Reads the characters from the file.
'''file = open("students.txt", "r")
data = file.read(5)
print(data)
file.close()'''

# readline() - It will read one line at a time from a file. 
'''file = open("students.txt", "r")
print(file.readline())
print(file.readline())
file.close()'''
# To overcome this writing multiple readline statements we use for loop
'''file = open("students.txt", "r")
for line in file:
    print(line)'''

# readlines() - It will reads all the lines from a file.
'''file = open("students.txt", "r")
print(file.readlines())
file.close()'''

# close() Method
# The close() method is used to close the file after performing file operations.

# Using with
# It automatically closes the file after the block of code is completed.
# We don't need to manually use close() when using the with statement.
# syntax
'''with open("filename", "mode") as file:
    statements'''

# Example
'''with open("sample.txt", "r") as file:
    data = file.read()
    print(data)'''

# readline()
'''with open("students.txt", "r") as file:
    for line in file:
        print(line)'''

# readlines()
'''with open("students.txt", "r") as file:
    print(file.readlines())'''

# Problems

# Store all prime numbers from 2 - 1000
'''primes = []
for i in range(2, 1001):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        primes.append(i)
print(primes)

file = open("primes.txt", "w")
for i in primes:
    file.write(str(i) + "\n")
file.close()'''

# Shopping bill generator - product_name, quantity, price --> Calculate individual product cost, Calculate total bill
'''d = {}
total = 0
for i in range(3):
    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))
    d[product_name] = [quantity, price]
    product_cost = quantity * price
    print(product_cost)
    total += product_cost
print("Total:", total)'''