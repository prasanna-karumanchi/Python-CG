# Modules
'''A Module is a Python file that contains reusable code such as variables, functions and classes, which can be used in another Python program.'''

# Types of Modules
'''1. Built-in Modules
2. User-defined Modules'''

# ---> Built-in Modules
# Math Module
'''The math module provides mathematical functions and constants to perform mathematical operations.'''
# import math
'''Function	     Purpose	            Example
sqrt()	       Square root	            sqrt(16) → 4.0
factorial()	   Factorial of a number	factorial(5) → 120
pow()	       Power of a number	    pow(2,3) → 8.0
ceil()	       Rounds up	            ceil(4.2) → 5
floor()	       Rounds down	            floor(4.8) → 4
pi	           PI value	                3.14159...
log()	       Logarithmic value	    log(10)
sin()	       Sine value	            sin(30)
cos()	       Cosine value	            cos(30)
tan()	       Tangent value	        tan(45)'''

# Random Module
'''The random module is used to generate random numbers and select random elements from a sequence.'''
# import random
'''Function	            Purpose
randint(a,b)	    Generates random integer including both a and b
random()	        Generates random float between 0 and 1
randrange()	        Generates random number from a given range
choice()	        Selects one random element
choices()	        Selects multiple random elements; repetition possible
sample()	        Selects unique random elements without repetition
shuffle()	        Randomly changes the order of elements'''

# Sys Module
'''The sys module provides access to Python interpreter-related information and functions.'''
# import sys
'''Function / Attribute	         Purpose
sys.version	                    Python version
sys.platform	                Operating system platform
sys.exit()	                    Stops program execution
sys.path	                    Displays module search paths
sys.argv	                    Command-line arguments
sys.getsizeof()	                Returns object memory size in bytes'''

# Platform Module
'''The platform module provides information about the computer's operating system and hardware environment.'''
# import platform
'''Function	          Purpose
system()	            Operating system name
release()	            OS release version
machine()	            Machine hardware name
processor()	            Processor information
python_version()	    Python version'''

# Collections Module
'''The collections module provides specialized container datatypes as alternatives to Python's general-purpose built-in containers like list, tuple and dictionary.'''
# import collections
'''Function / Type	   Purpose
Counter()	        Counts the frequency of elements in an iterable.
defaultdict()	    Creates a dictionary with a default value for missing keys.
deque()	            Creates a double-ended queue to add and remove elements from both ends.
append()	        Adds an element to the right end of deque.
appendleft()	    Adds an element to the left end of deque.
pop()	            Removes an element from the right end.
popleft()	        Removes an element from the left end.'''

# Itertools Module
'''The itertools module provides functions to create efficient iterators for looping and working with combinations of data.'''
# import itertools
'''Function	       Purpose
permutations()	  Generates all possible arrangements of elements where order matters.
combinations()	  Generates unique selections of elements where order does not matter.
product()	      Generates the Cartesian product of two or more iterables.'''

# Datetime Module
'''The datetime module is used to work with dates, times and date-related calculations.'''
# import datetime
'''Class	    Purpose
datetime	  Both date and time
date	      Only date
time	      Only time
timedelta	  Difference or duration between dates and times'''