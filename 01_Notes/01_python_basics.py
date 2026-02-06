""" 01 AREA OF THE SQUARE"""
# """len = int(input("Enter the legth of the square:"))
# wid = int(input("Enter the width of the square:" ))
# area = len * wid
# print(area, "meter/square")"""

"""02 AVG OF TWO FLOATING NUMBERS"""
# """num1 = float(input("enter first floting num:"))
# num2 = float(input("Enter the second floating num:"))
# avg = num1 +num2/2
# print("The avg of the numbers is:",avg)"""

"""03 STRING FUNCTIONS"""
"""01 str.endswith()"""
# str = "Hey there i am leaarning python"
# print(str.endswith("on"))

"""02 str.capitalize()"""
# str = "hey there i am leaarning python"
# print(str.capitalize())

"""03 str.replace()"""
# str = "Hey there i am leaarning python"
# print(str.replace("i am","you are"))

"""04 str.find()"""
# str = "Hey there i am leaarning python"
# print(str.find("a"))

"""05 str.count()"""
# str = "Hey there i am am leaarning python"
# print(str.count("am"))

"""EXAMPLE"""

"""04 practice questions of strings"""
""" 01 Wap to input user's first name and print it's length"""

# name = input("Enter your name: ")
# print(len(name))

"""02 Wap to find the occurence of 'S' in a string"""

# str = "string starts with s"
# print(str.count("s"))

"""05 CONDITIONAL OPERATORS"""

# age = int(input("Enter your age: "))
# if(age > 15):
#         print("Can vote & apply for license")
# elif(age > 18 ):
#         print("you are now able to drive")
# else:
#         print("Sorry! You aren't able to drive yet")

"""EXAMPLE"""

"""06 GRADE STUDENTS BASED ON MARKS"""
# marks = int(input("Enter the matrks :\n"))
# if(marks>=90):
#         grade = "A"
# elif(90>marks>=80):
#         grade = "B"
# elif(80>marks>70):
#         grade = "C"
# else:
#         grade = "D"
# print("The grade of the student is ->",grade)

"""PRACTICE QUESTIONS"""
"""Wap to check if a num entered by user is odd or even"""
# num1 = int(input("Enter any number: "))
# if(num1%2==0):
#         print("EVEN NUMBER\n")
# else:
#         print("ODD NUMBER")

"""Wap to find greatest of 3 num entered by user"""
# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))
# num3 = int(input("Enter the third number: "))
# if(num1>num2>num3):
#         print(num1 ,"is the grestest number among three\n")
# elif(num2>num1>num3):
#         print(num2,"is the greatest number mong three\n")
# else:
#         print(num3,"is the greatest number mong three")

"""Wap to check if the is a multiple of 7 or not"""
# num = int(input("Enter any number: "))
# if(num%7==0):
#         print("The number is multiple of 7\n")
# else:
#         print("The number is not a multiple of 7")

"""07 LIST & TUPLE"""
"""LIST.APPEND"""
# list = [10,45,24,56,50,60]
# list.append(500)
# print(list)

"""LIST.SORT"""
# list = [6,3,8,0,1,5,2,4,7,9]
# list.sort()
# print(list)

"""LIST.SORT(reverswe=TRUE)"""
# list = [6,3,8,0,1,5,2,4,7,9]
# list.sort(reverse=True)
# print(list)

"""SORTING OF THE SRING(Ascending)"""
# list = ["aditya", "deepak","bhasker","garima","charan"]
# list.sort()
# print(list)

"""(Desceding) OF STRINGS """
# list = ['a','e','g','c','d','b']
# list.sort(reverse=True)
# print(list)

"""STORING A LIST INTO A LIST """
# lst = [1,2,3,[6,5,4]]
# print(lst)
# print(lst[3][1])          

"""LIST.REVERSE"""
# list = [6,3,8,0,1,5,2,4,7,9]
# list.reverse()
# print(list)

"""LIST.INSRET"""
# list = [6,3,8,0,1,5,2,4,7,9]
# list.insert(4,0)
# print(list)

"""LIST.REMOVE"""
# list = [6,3,8,0,1,2,1,5,2,4,7,1,9]
# print(list[4])
# list.remove(1)
# print(list)
# print(list[4])

"""LIST.POP"""
# list = [6,3,8,0,1,2,1,5,2,4,7,1,9]
# list.pop(0)
# print(list)

"""TUPLES"""
"""TUP.INDEX()"""
# tup = [6,3,8,0,1,2,1,5,2,4,7,1,9]
# tup = tup.index(6)
# print(tup)
"""TUP.COUNT()"""
# tup = [6,3,8,0,1,2,1,5,2,4,7,1,9]
# tup = tup.count(1)
# print(tup)

"""PRACTICE QUESTIONS"""
"""01"""
# movies = []
# mov1 = input("Enter 1st movie: ")
# mov2 = input("Enter 2nd movie: ")
# mov3 = input("Enter 3rd movie: ")
# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
# print("Your fav movies are =>",movies)
"""02"""
# list = [1,2,3,2,1]
# a = list.copy()
# print("a == list == : ",list)
# list.reverse()
# print(list)
# if(a == list):
#         print("LIST CONTAINS PALINDROME OF ELEMENTS")
# else:
#         print("LIST DOESN'T CONTAINS PALINDROME OF ELEMENTS")
"""03 count the num of students with A grade"""
# tup = ("C","D","A","A","B","B","A")
# a = tup.count("A")
# print("Number of students with A grade =>",a)
"""04 STORE ABOVE VALUES IN LIST & SORT A TO D"""
# tup = ("C","D","A","A","B","B","A")
# list = []
# list.append(tup[0])
# list.append(tup[1])
# list.append(tup[2])
# list.append(tup[3])
# list.append(tup[4])
# list.append(tup[5])
# list.append(tup[6])
# print("List is => ",list)
# list.sort()
# print("Sorted list is =>",list)

"""DICTIONARY """
'''01'''
# student = {
#         "name" : "Chandan Bisht",
#         "course" : "B-tech",
#         "sub" : "[physics,pps,maths,electruical]",
#         "section" : "CSE"
# }
# print(student)

'''02 NESTED DICT'''
# dict = {
#         "name" : "Chandan Bisht",
#         "course" : "B-tech",
#         "sub" : "[physics,pps,maths,electruical]",
#         "marks" : {
#                 "physics" : 95,
#                 "maths"  : 98,
#                 "chem" : 95
#         }
# }
# print("Nested dictionaryis => ",dict)
# print(dict["marks"])
# dict["sub"] = "electrical"
# print(dict)

"""03 DICTIOTNARY METHODS"""

'''mydict.key()'''
# student = {
#          "name" : "Chnadan Bisht",
#          "course" : "B-tech",
#          "sub" : "[physics,pps,maths,electruical]",
#          "section" : "CSE"
# }
# print(student.keys())

'''mydict.values'''
# student = {
#          "name" : "Chandan Bisht",
#          "course" : "B-tech",
#          "sub" : "[physics,pps,maths,electruical]",
#          "section" : "CSE"
#  }
# print(student.values())

'''mydict.items'''
# student = {
#          "name" : "Chnadan Bisht",
#          "course" : "B-tech",
#          "sub" : "[physics,pps,maths,electruical]",
#          "section" : "CSE"
#  }
# print(student.items())         # gives (key:value) pairs in the form of Tupples

'''mydict.get()'''
# student = {
#          "name" : "Chandan Bisht",
#          "course" : "B-tech",
#          "sub" : "[physics,pps,maths,electruical]",
#          "section" : "CSE"
#  }
# print(student["name"])
# print(student.get("sub"))
# print(student.get("section"))

'''mydict.update()'''
# student = {
#          "name" : "Chandan Bisht",
#          "course" : "B-tech",
#          "sub" : "[physics,pps,maths,electruical]",
#          "section" : "CSE"
#  }
# student.update({"colour" : "Fair"})
# print(student)

"""* STORING A DICTIONARY INTO A LIST"""
# dict1 = {
#     "name" : "Chandan",
#     "grad": 'A+',
#     "mark": 98
#     }
# dict2 = {
#     "name" : "anuj",
#     "grad": 'A+',
#     "mark": 67
#     }
# lst = [1,2,dict1,dict2]
# print("Our list is:\n")
# print(lst)
# print(lst[2]["name"])       # accessing the value of the key "name" of dict1 in the list

"""SETS"""

'''01 set.add(ele)'''
# set1 = {1,2,2,3,3,3}
# set1.add(1.5)
#set1.add(5)
#set1.add((9,0,8,7,6)) # we also can add a tupple but not to list and dictionary
# print(set1) # this returns {1,2,3,5} because set ignores duplicate values

'''02 set.remove(ele)'''
# set1 = {1,2,2,3,3,3}
# set1.remove(2)
# print(set1)    # dupicate 3 are ignored

'''03 null_set'''
# null_set = set()
# print(type(null_set))

'''04 set.clear()'''
# set1 = {1,2,2,3,3,3}
# set1.clear()
# print(type(set1))
# print(set1)

'''05 set.pop()'''
# set1 = {"hello","world","apnacollege","coding","python"}
# print(set1.pop())

'''06 set.umion()'''
# set1 = {"hello","world","apnacollege","coding","python"}
# set2 = {1,2,3,4,5,}
# print(set1.union(set2))/

'''07 set.intersection()'''
# set1 = {"hello","world",1,"apnacollege","coding","python"}
# set2 = {1,2,3,"hello",4,"apnacollege"}
# print(set1.intersection(set2))

"""PRACTICE QUESTIONS"""

'''01 STORE WORD MEANINGS IN PYTHON DICTIONARY'''
# dict = {
#         "table" : ["a piece of furniture" "list of fact & figure"],
#         "cat"   : "a small animal"
# }
# print(dict)

# '''02'''
# subs = {"python","java","C++","python","javascript","java","python","java","C++","C"}
# print("Number of classrooms are =>",len(subs)) # THE LENGTH OF THE SET "SUBS" IS THE NO OF CLSSRMS

'''02 '''
# dict = {}
# x = int(input("Enter marks of physics : "))
# dict.update({"physics": x})            # physics is 'key' & x = ? is the value here
# y = int(input("Enter marks of chemistry : "))
# dict.update({"chemistry": y})           # chemistry is 'key' & y = ? is the value here
# z = int(input("Enter marks of maths : "))
# dict.update({"maths": z})               # maths is 'key' & z = ? is the value here
# print(dict)

'''03 '''  # THIS IS THE WAY TO STORE DIFF. DATA TYPES IN A SET SEPRATELY
# set = {
#     ("float",9.0),
#     ("int",9)
# }
# print(set)


"""PASSWORD GENERATOR """
# import random
# import string
# b = int(input("How long password do you want :"))
# code = b
# pas = string.ascii_letters + string.ascii_uppercase + string.punctuation + string.ascii_lowercase

# a = ""
# for i in range(code):
#     a  += random.choice(pas)
# print("Suggest a strong password Yes/No:")
# choice = input("")

# if (choice == "yes"):
#     print("Here is your password = ",a)
# else:
#     print("OKAY !")

"""lambda function"""
# num = lambda n:n**3
# print(num(3))


