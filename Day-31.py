# Regex - Regular Expressions
'''It is a special type of characters to form searching patterns.'''
'''Regular Expression (Regex) is a sequence of characters used to search, match, extract, and validate specific patterns in a string.'''

# Meta characters

# ^ ---> startswith
# $ ---> endswith
# . ---> one character
# ? ---> zero or one characters
# + ---> one or more characters
# * ---> zero or more characters
# \d ---> digit - 0-9
# \w ---> any character - 'a', _
# \s ---> space
# {n} ---> length - {5}
# [a-z] ---> sequence - any one character - [0-9]

'''import re
text = "python programming conducting in room no 1"
print(re.match("programming", text))
print(re.search("programming", text))
print(re.findall("python", text))
print(re.fullmatch("python",text))
print(re.sub("python", "java", text))'''

# Validate Mobile Number
# import re
# ph = "7382171666"
# pattern = r"\d{10}"
# if re.fullmatch(pattern, ph):
#     print("Valid mobile number")
# else:
#     print("Invalid mobile number")

# Validate Indian Mobile Number
# import re
# ph = "7382171666"
# pattern = r"[6-9]\d{9}"
# if re.fullmatch(pattern, ph):
#     print("Valid mobile number")
# else:
#     print("Invalid mobile number")

# Validate Country Mobile Number
# import re
# ph = "+91 7382171666"
# pattern = r"\+91 [6-9]\d{9}"
# if re.fullmatch(pattern, ph):
#     print("Valid mobile number")
# else:
#     print("Invalid mobile number")

# Validate email
# import re
# # sample_email = "abc.def@gmail.com" - r"\w+\.?\w+@\w+\.\w+"
# username = "prasannakarumanchi20@gmail.com"
# pattern = r"\w+@\w+\.\w+"
# if re.fullmatch(pattern, username):
#     print("Valid email")
# else:
#     print("Invalid email")

# Removing spaces
# import re
# sentence = "python         is    in room number       1"
# # modified_sentence = "python is in room number 1"
# m = re.sub(r"\s+", " ", sentence)
# print(m)



# Problems
# Extract all numbers from a sentence
    # s = "python 3, Hi students, 34, you can contact me on 7382171666"
# import re
# s = "python 3, Hi students, 34, you can contact me on 7382171666"
# pattern = r"\d+"
# print(re.findall(pattern, s))

# Find all words starting with capital letters - find all - [A-Z]
# import re
# s = "Python iS a programming Language"
# pattern = r"[A-Z]+\w+"
# print(re.findall(pattern, s))

# Check whether a username contains only letters and numbers [A-Za-z0-9] valid or invalid
# import re
# username = "Prasanna666"
# pattern = r"[A-Za-z0-9]+"
# if re.fullmatch(pattern, username):
#     print("Valid username")
# else:
#     print("Invalid username")

# Extract all the emails from the text
    # t = user 1 mail is abc@mail.com, user 2 mail is user2@gmail.com and CEO mail is CEO@gmail.com- findall (pattern, t)
# import re
# t = "user 1 mail is abc@mail.com, user 2 mail is user2@gmail.com and CEO mail is CEO@gmail.com"
# pattern = r"\w+@\w+\.\w+"
# print(re.findall(pattern, t))

# Remove all digits from string
# import re
# s = "Prasanna666Karumanchi333"
# m = re.sub(r"\d+", " ", s)
# print(m)

# Replace every vowel with star [AEIOUaeiou+, "*"]
# import re
# s = "Prasanna"
# m = re.sub(r"[AEIOUaeiou]", "*", s)
# print(m)

# Check wether a email ends with .com - $
# import re
# s = "abc@gmail.com"
# pattern = r".com$"
# if re.search(pattern, s):
#     print("Yes")
# else:
#     print("No")