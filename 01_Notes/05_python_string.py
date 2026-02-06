"""BASIC CODE TO PRINT A STRING """
# s = "Chandan Bisht"
# print(type(s))
# print(s[8])
# print(len(s))
# s1 = s+s[0]
# print(s1)

"""MULTILINE STRING """

# a = """I am learning 
# python with geeks for geeks"""
# print(a)

"""ACCESSING THE CHARACTERS OF THE STRING"""
s  = "GEEKSFORGEEKS"
# print(s[-1])
# print(s[-10])
# print(s[12])

"""STRING SLICING"""

# s  = "CHANDAN BISHT"
# print(s[4:len(s)])

"""UPDATION THE STRING"""
# s = "cHANDAN BISHT"     # old string
# s = "C" + s[1:]     # updation
# print(s)/

"""DELETING THE STRING"""
# s  = "chandan"
# print(s)        # string exists
# del s              # here string deleted
# print(s)           # now it will give error 

"""UPDATING THE STRING """
# s = "hello! chandan"
# s = "H" + s[1:]     # method 1 for updation
# print(s)
# s1 = s.replace("chandan"," CHANDAN BISHT")      # method 2
# print(s1)

"""STRIP()"""
# s = "  C "
# print(s)            # it will print  C with space
# s1 = s.strip()
# print(s1)            # it will print  C without space

"""CONCATANATION(+) """
# s1 = "Hello! "
# s2 = "Chandan bisht"
# s3 = s1 + "" + s2
# print(s3)

"""REPEATATION(*) """
# s1 = "Chandan\n"
# print(s1*5)

"""FORMATTING """
# name = "Chandan"
# s1 = "My name is {} Bisht".format(name)
# print(s1)

"""EXAMPLE OF FORMATTING"""
# name  = "karan"
# age = 19
# print("MY name is {1} and i  am {0} years old".format(age,name))        # here name and age are values & {} are parameters


"""EXAMPLE OF FORMATTING"""    
# positional arguments in order
# print("{} love {}!!".format("me","myself"))  

# # changing the order using index
# print("{1} love {0}".format("me","myself"))

# # keyword arguments 
# print("{gfg} is a {0} science portal for {1}".format("computer","geeks" ,gfg = "geeksforgeeks"))

"""FORMATTING WITH TYPE SPECIFIERS """

# product,brand, price,issues,effect = "smartphones","Amazon",12000,"bug","trouble"
# print("{:<20} is a popular elactronic brand".format(brand))     # {:<20} adds 20 spaces after brand name
# print("They have {} for {:}rs".format(product,price))
# print("I wondered why the programme was {} me turns out it was a {}".format(effect,issues))
# print("truncated product name {:.5}".format(product))

"""HANDLING LARGE DATA WITH FORMATTING"""

# def formatted_table(a,b):
#     for i in range(a,b):
#         print("{:*>6d} {:*>6d} {:*>6d} {:*>6d}".format(i,i**2,i**3,i**4))           # 6d adds 6 spaces here d is used for integers
# formatted_table(3,10)

"""STRING METHODS """
"""capitalize()"""  
# converts first character to capital
# s = "chandan bisht"               
# s1 = s.capitalize()
# print(s1)

"""casefold()"""
# coverts whole string in lowercase
# s = "CHANDAN BISHT"
# s1 = s.casefold()
# print(s1)

"""center()"""
#   align the string to the center
# s = "Chandan"
# s1 = s.center(20,"*")
# print(s1)

"""swapcase()"""
# swaps the characters
# s = "ChAnDaN"
# s1 = s.swapcase()
# print(s1)

"""title()"""
# string to title case
# s = "chandan bisht"
# s1 = s.title()
# print(s1)


"""CHARACTERS"""
"""count()"""
# returns the occurence of substrings
# s = "CHANDAN BISHT"
# s1 = s.count(("A"))
# print("A occures in the string ",(s1),"times")

"""a .use of count() with start and end parameters"""
# s = "CHANDAN BISHT"
# s1 = s.count("BISHT",7,len(s))
# print(" BISHT occures in the string ",(s1),"times")

"""occurences of the characters using count()"""

# s = "hello world"
# s1 = s.count("l")
# print("occurences of l is",s1,"times")

"""b .occurence of characters using loops"""

# s = "hello world"
# target = "l"
# count = 0
# for i in s:
#     if (i == target):
#         count += 1
# print(count)

"""c .occurence of characters using collections.counter"""

# from collections import Counter
# s = "chandan chandan bisht"
# count = Counter(s)
# print(count["a"])       # counter only counts occurence of characters

"""SUBSTRINGS"""

""" occurence of substring using str.count()"""
# s = "hellohellohellohellohellohello"
# s1 = s.count("hello")
# print("occurence of hello in the string is",s1,"times")

"""occurence of substring using for loop with slicing"""
# s1 = "hellohellohello"
# s = "hello"
# count = 0
# for i in range(len(s1)-len(s)+1):
#     if (s1[i:i+len(s)]==s):
#         count += 1
# print(count)

"""occurence of substring using generator expression"""
# s = "hello hello hello world i am here!"
# s1 = "hello"
# c = sum(1 for i in range(len(s)-len(s1)+1)if (s[i:i+len(s1)]==s1))
# print("occurence of hello is", c,"times")

"""LIST COMPREHENSION"""

# list = [1,2,3,4]
# s = [i+(i+1) for i in list]
# print(s)

"""printing even numbers using list comprehension"""
 
# list = [2,3,4,5,6,7,8,9,10]
# a = [i for i in list if i % 2 == 0]
# print(a)

"""creating a list using comprehension from range"""

# a = [i for i in range(10)]
# print(a)

"""find all the combination of(x,y)"""

# a = [(val,x) for val in range(3) for x in range(3)]
# print("Combinations of the given numbers :")
# print(a)

"""lists flatenning """

# list = [[1,2,3,4,5],[6,7,8,9,10]]
# a = [ele for ele in list for ele in ele]
# print(a)

"""NESTED LISTS COMPREHENSIONS"""
"""using loops""" # creating matrix of(5x5)

# mat = []
# for i in range(5):
#     mat.append([])
#     for j in range(5):
#         mat[i].append(j)
# print(mat)

"""nested listss using comprehensions"""
# creating  a matrix using comprehension of (5x5)

# a = [[i for i in range(5)] for j in range(5)]
# print(a)

"""filtering the list using list comprehension"""
"""filtering means only print odd nums or some spacial nums"""

# a = [[1,2,3,4,5],[6,7,8,9,10]]
# a = [val for val in a for val in val if val%2 != 0]
# print(a)

"""slicing of list comprehension"""

# list = [1,2,3,4,5,6,7,8,9,10]
# a = [val**2 for val in list [1:8:2]]   # [start:stop:step]
# print(a)

"""filtering even numbers from list"""

# list = [1,2,3,4,5,6,7,8,9,10]
# a = [i for i in list[1:11] if i%2 == 0]
# print(a)

"""Nested list comprehension in slicing"""

# list = [[1,2],[3,4,5],[6,7,8,9,10]]
# a = [i for i in list[1:9] for i in i]
# print(a)

"LEMBDA FUNCTIONS IN PYTHON"
# lembda is used for temporary function

# def add(x,y):
#     return x+y
#     lambda x,y:x+y
# print(add(3,10))

"""Just printing lambda"""
# string = "dslsdhv"                   # here we aren't call lambda but just printing it so,
# print(lambda string: string)       # it will give the adderess where variable string stored

"""print a list by variable,list comprehension and lembda()"""

# # By simple variable
# list_ = [0,1,2,3,4,5,6,7,8,9]
# print(list_)

# # By list comprehension
# comp_list = [i for i in list_]
# print(comp_list)

# # By lambda function
 
# l_list=list(map(lambda x:x,list_))
# print(l_list)
         #   OR
# list1 = list(map(lambda i:i,range(1,10)))
# print(list1)

"""zip()"""
# names = ['john','alice','bob','lucy']
# scores = [89,90,75,92]
# res = zip(names,scores)        # combines multible lists, strings,dicts
# print(list(res))

"""example of zip()"""
# a = [1,2,3]
# b = ['c','b','a']
# # when two iterables are passed in zip()
# r = zip(a,b)
# print(list(r))
# # single iterable is passed in zip()
# s = zip(a)
# print(list(s))
# # when nom iterable is passed in zip()

"""interesting code of zip()"""
# a = list(zip( range(5), range(2)))
# print(a)

"""unzipping the data  with zip()"""

# a = [('Apple',10),('Banana',20),('orange',30)]
# fruits,quantities = zip(*a)
# print("Fruits: ",fruits)
# print("Quantities: ",quantities)

"""examples of zip()"""
"""01"""

# numbers = [1,2,3]
# letters = ['a','b','c']
# z = zip(numbers,letters)
# for i in z:
#     print(list(i))

"""02 """

# names = ['Alice','Bob']
# ages = [25,30]
# cities = ['New York','Los Angeles' ]
# comb = zip(names,ages,cities)
# print(list(comb))

"""03 """
# for a ,b in zip([1,2,3],['x','y','z']):
#     print(a,b)

"""string comperision"""
# s1 = "apple"
# s2 = "banana"
# print(s1==s2)
# print(s1!=s2)
# print(s2>s1)        # size
# print(s1>s2)

"""case insensitive comperison"""
# s1 = "Apple"
# s2 = "apple"
# print(s1==s2)                       # False
# print(s1.lower() == s2.lower())     # True
# print(s1.lower() == s2)             # True

"""startswith()"""
# s1 = "Chandan Bisht"
# r = s1.startswith("B",8)          # at index 9 alphabet B is in string 
# print(r)

"""endswith()"""
"""example 01."""
# s = "Geeksforgeeks"
# r = s.endswith(("geeks","com","ord") )         # tuple of substrings
# q = s.endswith(("dhak","com","ord"))        # tuple of substrings
# print(r)                                 # True because geeks is also in the option in tuple
# print(q)                                # False because geeks is not in the option in tuple

"""example 02."""
# s = "Geeksforgeeks"
# r = s.endswith("geeks",7,13)        # geeks comes between 7 to 13 so True
# a = s.endswith("geeks",10,13)       # geeks does comes between 10 to 13 so False
# print(r,a)

"""find()"""
# s = "Geeksforgeeks"
# r = s.find("for")       # it will give the first index of for
# print("for, is at index: ",r) 

"""replace()"""
"""example 01."""
# s = "apple apple apple banana apple banana"
# r = s.replace("apple","seb",3)
# print(r)

"""example 02."""
# s = "subway suffer"
# r = s.replace("s","t")
# print(r)

"""join()"""
# s = ['anshul','is my only','friend']        
# print( " ".join(s))

# # join() gives error if non string element is in list

# s = ['anshul','is my only',5,'friend']        
# print( " ".join(s))                   # ERROR

"""converting the integer to string"""
"""Using str()"""
"""Example"""

# s = 98
# r = str(s)
# print(r)
# print(type(s))          # here s was integer
# print(type(r))          # here it is a string now

"""convert list to string"""
# list = [1,2,3,4,5]
# r = str(list)
# print(r)
# print(type(r))

"""convert dictnary to string"""
# dict = {
#     "Name" : "Chandan Bisht",
#     "Roll No": 10,
#     "Sem": "2nd"
# }
# s = str(dict)
# print(s,  type(s))

"""expandtabs() method"""
# replaces all tabs with spaces
"""example 01."""
# s = "Name\tAge\tLocation"
# r1 = "A\tB\tC"
# res = s.expandtabs()
# r2 = r1.expandtabs(8)
# print(res)
# print(r1)
"""example 02."""
# r1 = "A\tB\tC"
# r2 = r1.expandtabs(3)   # because we axpand space size 3 time here
# print(r1)           # A is at 0 after two spaces B is at 3 after two morw spaces C is at 6
# print(r2[3])        # B is at index 3 

"""formet_map() method"""
# returns all key's value
"""example 01."""

# dict = {"a" : "john","b": "winky"}
# print("{a}'s last name is => {b} ".format_map(dict))

"""example 02."""
# c = {'x':"chandan bisht",'y':"software engineer"}
# print("His name is {x} and he is a {y} in Google company.".format_map(c))

"""index() method"""
# similar to find() but returns error if substring not found in string
"""example 01."""
# s = "Geeksforgeeks"
# r = s.index("for")       # it will give the first index of "for"
# print("for, is at index: ",r) 

"""example 02."""
# s = "Geeksforgeeks"
# r = s.index("for")       # it will give error because "FOR" is not in sdef
# print("for, is at index: ",r) 

"""PRINTING DATE TIME USING DATETIME MODULE"""
# import datetime

# today = datetime.datetime.today()
# print(f"{today:%c, %d, %Y,%m}")
#include <stdio.h>

