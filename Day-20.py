# Built-in modules

#--->math

# Square root
'''import math
print(math.sqrt(16))'''
            # or
'''from math import sqrt as square_root
print(square_root(36))'''

# another approach
'''import math
from math import sqrt
print(sqrt(9))'''

# Factorial
'''import math
print(math.factorial(9))'''
             # or
'''from math import factorial as f
print(f(5))'''

# PI value
'''import math
print(math.pi)'''

#alias
'''import math as m
print(m.sqrt(36))
print(m.factorial(5))
r=m.pi
print(r)'''

# Types of math module
'''import math
print("pi:",math.pi)
print("power:",math.pow(2,3))
print("ceil:",math.ceil(4.8))
print("floor:",math.floor(4.9))
print("factorial:",math.factorial(5))
print("log value:",math.log(10))
print("sin:",math.sin(30))
print("cos:",math.cos(30))
print("tan:",math.tan(100))'''

# circle area - pi * r ** 2
'''import math
radius=5
area=math.pi*math.pow(radius,2)
print(area)'''

#--->random

# print("random builtin module")

# randint
'''import random
print(random.randint(1,6))''' # 6 would also be included unlike range function

# random
'''import random
print(random.random())''' # 0 to 1

# randrange
'''import random
print(random.randrange(1,10))'''# last number excluded 

# Rakhis
'''import random
rakhis=["designed","home_made","silver_rakhi","thread"]
print(random.choice(rakhis))'''  # Choice - any iterable accepted (any datatype in the iterable)
# print(random.choices(rakhis,k=3))  # Choices may result in duplicates or may result uniquely

# Sample
'''import random
numbers=[10,20,30,40,50]
print(random.sample(numbers,3))''' # No duplicates would occur only unique values

# Shuffle
'''import random
numbers=[10,20,30,40,50]
random.shuffle(numbers)
print(numbers)'''

#--->sys

# print("sys builtin module")

# version and platform checking
'''import sys   # hardware related information for the computer
print(sys.version)
print(sys.platform)'''

# Vote eligibility check
'''import sys
age = 15
if age < 18:
    print("Not eligible")
    sys.exit()  #to stop the execution 
print("Eligible")'''

# Path checking
'''import sys
print(sys.path)'''

#--->platform

'''import platform
print(platform.system())
print(platform.release())
print(platform.machine())
print(platform.processor())
print(platform.python_version())'''

#--->collections

# import collections

# Counter
'''from collections import Counter
name = "Codegnan"
r = Counter(name)
print(r)
nums = [1, 2, 3, 4, 1, 3, 10, 2, 2]
n = Counter(nums)
print(n)'''

# defaultdict
'''from collections import defaultdict
d = defaultdict(int)
d["apple"] = 1
print(d["name"])
# dic = {'a':2,'b':5,'c':10}
# print(dic.get('x'))
# d = {}
# print(d.get('name'))'''

# deque - double ended queue
'''from collections import deque
d = deque([1,2,3])
d.append(4)
d.appendleft(10)
d.pop()
d.popleft()
print(d)'''

#--->itertools

# permutations
'''from itertools import permutations   #the way in which the data present is arranged
numbers=[1,2,3,5]
print(list(permutations(numbers)))'''

# combinations
'''from itertools import combinations  #the way in which data is arranged in a unique uniques i.e ., if (1,2) is there , there wont be (2,1)
numbers=[1,2,3,4]
print(list(combinations(numbers,3)))'''

# product
'''from itertools import product
a = [1, 2, 4]
b = ['A', 'B', 'C']
print(list(product(a, b)))'''

#--->datetime

'''from datetime import datetime
now = datetime.now()
print(now)
print()
print(now.year)
print(now.month)
print(now.day)
print()
print(now.hour)
print(now.minute)
print(now.second)'''

# date
'''from datetime import date
today = date.today()
print(today)'''

# manual creation of a date
'''from datetime import date
d = date(2026, 6, 8)
print(d)'''

# timedelta - duration between dates
'''from datetime import date, timedelta
today = date.today()
future = today+timedelta(days=30)
print(future)

past = today - timedelta(days=100)
print(past)'''

# Example
'''from datetime import datetime
now = datetime.now()
print(now.strftime("%H:%M:%S")) # %H, %M, %S, %y
print(now.strftime("%d/%m/%Y"))
print(now.strftime("%d-%m-%Y"))'''