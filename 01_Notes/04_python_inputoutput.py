""" PRIGRAMME TO OPEN, READ & CLOSE THE FILE"""

# f = open("demo.txt", "r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

"""PRINT ONLY ONE LINE OF YOUR DATA AT A TIME"""
'''ALSO SHOW THAT IT IS A STRING TYPE'''
# f = open("demo.txt", "r")
# line1 = f.readline()
# print(line1)
# print(type(line1))
# line2 = f.readline()
# print(line2)
# print(type(line2))
# f.close()

""" ADDITIONAL INFO """
# f = open("demo.txt", "r")
# data = f.read()
# print(data)     # here pointer is at the end of the data so 
# line1 = f.readline()        # here it has nothing to print hence it prints empty space
# print(line1)
# line2 = f.readline()        # EMPTY
# print(line2)
# line3 = f.readline()        # EMPTY
# print(line3)
# f.close()

""" WRITING TO A FILE """
# f = open("demo.txt","w")        # w is the write mode
# f.write("I have learned many things in python now")    # my old data is now fully changed with this line
# f.close()       # my old data was Hello ! My name is chandan Bisht ....

""" APPENED TO A FILE """   # "append" adds data at the end of old data
# f = open("demo.txt","a")    # "a" is appened
# f.write("Now i love it.")     # this string adds at the end of old data due to "a"(append).
# f.close()

"""A NON EXISTING FILE"""
# f = open("chandan.txt","w")     # python makes non existing file only under "w" and "a" mode
# f . close()

"""" (r+) MODE """
# f = open("demo.txt","r+")
# f.write("CHANDAN ")     # this will overwrite at the beginning of old data
# print(f.read())         # this lline will print data from "have" because now the pointer is just next to N of CHANDAN
# f.close()

"""(w+) MODE """
# f = open("demo.txt","w+")       # using "w+" mode our old data will be totally erase
# f.read()                        # we can check that data is erased
# f.write("Hey! Who are you")   # now we can write new data using f.write
# f.close()

"""(a+) MODE """
# f = open("demo.txt","a+")       # adds new data at the end of old data
# f.read()                        
# f.write("abc")   
# f.close()

""" with SYNTAX """
# with open("demo.txt","r") as f:
#     data = f.read()
#     print(data)       # THERE IS NO NEED TO CLOSE THE FILE "WITH" SYNTAX AUTOMATICALLY CLOSE THE FILE

"""DELETING A FILE  """
# import os       # "os" is called a module here which stands for "operating system"
# os.remove("chandan.txt")        # func. remove used only under os module 
                                # remove function deletes the file 

"""PRACTICE QUETIONS """
""" 01.CREAT A NEW FILE 'practice.txt'. ADD SOME DATA """
# f = open("practice.txt","w")
# # f.write("Hi everyone\n we are learning file\nusing java.\n ")
# # f.write("i like programming in java")
# f.close()

"""02.WAF THAT REPLACE ALL ACCURANCE OF JAVA WITH PYTHON IN ABOVE FILE"""
# f = open("practice.txt","r")
# data = f.read()
# new_data = data.replace("java","python")
# print(new_data)    # we have change the java with python but in file "practice" java is not replaced with python

# f = open("practice.txt","w")
# f.write(new_data)           # now here the word python is replaced with java in the file named ("practice.txt")
# f.close()

""" 03.SEARCH THE WORD 'LEARNING' EXISTS IN THE FILE OR NOT"""
# word = "learning"
# f = open("practice.txt","r")
# data = f.read()
# if (data.find(word)!= -1):
#     print("FOUND")
# else:
#      print("NOT FOUND")
# f.close()

#*** we can also convert this ques. into the function

# def the_function():
#     word = "learning"
#     f = open("practice.txt","r")
#     data = f.read()

#     if (data.find(word) != -1):
#         print("FOUND")
#     else:
#         print("NOT FOUND")
# the_function()

"""READ FIRST n LINES OF THE FILE 'demo.txt'"""
# with open("demo.txt","r") as f:
#     n = int(input("enter number of lines: "))
#     for a in range(1,n+1):
#         c = f.readline()
#         print(c,end = "")

"""Waf that count the number of "Me" and "My" words present in STORY.TXT ."""
# def chandan():
#     with open("STORY.TXT","r")as f:
#         data = f.read()
#         a  = data.split()
#         count = 0
#         for i in a:
#             if i == "Me" or i == "My" or i == "me" or i == "my":
#                 count = count + 1
#         print(count)
        
# chandan()

"""FABONACCI SEQUENCE """

# n = int(input("Enter the number: "))
# n1 = 0
# n2 = 1
# count = 0
# print("The fabonacci series is => ",end = "")
# while count <= n:
#     print(n1,end = ",")
#     nth = n1 + n2
#     n1 = n2
#     n2 = nth
#     count += 1
    
"""01 """    
# def func(x = []):
#     x.append(1)
#     print(x)
# func()
# func()

"""02 """
# func()
# for i in range(3):
#     print(i)
# else:
#     print("DONE!")
"""03 """
# x = 5
# def func():
#     print(x)
#     x = 10
# func()

"""PATTERNS """
# n = int(input("Enter number of rows: "))              *  *  *  *  * 
# for i in range(0,n):                                    *  *  *  *
#     for j in range(n-i,n):                                *  *  *
#         print(end = " ")                                    *  *
#     for k in range(0,n-i):                                    *
#         print("* ",end ="")
#     print("\n")

