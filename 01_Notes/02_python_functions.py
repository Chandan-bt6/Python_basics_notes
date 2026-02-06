"""FUNCTIONS"""
# def  cal_sum(a,b):
#     sum = a + b
#     return (sum)
# x = cal_sum(12 , 23)
# y = cal_sum(30,50)
# print(x,y)

"""WAP TO PRINT AVG OF THREE NUMBERS USING FUNCTIONS """
# def avg(a,b,c):
   
#     sum = a+b+c
#     avg = sum/3
#     print(avg) 
#     return avg
# avg (1 ,2 ,3)

"""DEFAULT PARAMETERS"""
"""01"""
# def cal_prod(a=1,b=2):      # a and b are default values
#     print(a*b)
#     return a*b
# cal_prod()      # calling function with no arguments

"""02"""

# def cal_prod(a,b=2):    # a is non default value & b is a default value  
#     print(a*b)
#     return a*b         # non default value should come first
# cal_prod(3)     # Here a = 3 and b = 2

"""PRACTICE QUESTIONS"""
"""01. Waf print len of the list (list is a parameter)"""
# def find_len(list):
#     a = len(list)
#     print(a)
#     return list
# find_len([1,2,3,4,5,6])

''' OR '''
# num = [1,2,3,4,5,6]
# def find_len(num):
#     a = len(num)
#     print(a)
# find_len(num)
""" OR """
# cities = ["delhi","mumbai","nagpur","dehradun","chennai"]
# def find_len(cities):
#     print(len(cities))
#     return cities
# find_len(cities)

"""Waf to print element of list in a single line(list is parameter)"""
# list = ["CHANDAN","WEDS","AARADHYA","SRISHTI","VARTIKA"]
# def ele(list):
#     print(list[0],end=",")
#     print(list[1],end=",")      # sep function used when multiple strings we are there in print func
#     print(list[2],end=",")
#     print(list[3],end=",")
#     print(list[4])
# ele(list)

"""Waf to find the factorial of n (n is the parameter)"""
# n = int(input("Enter any number : "))
# def fact(n):
#     factorial = 1
#     for i in range(1,n+1):
#         factorial *= i
#     print(factorial)
#     return factorial
# fact(n)

"""Waf to convert USD to INR"""
# n = int(input("Enter USD : "))
# def inr (n):
#     rupee = 83 * n
#     print( n,"USD =",rupee,"INR")
#     return rupee
# inr(n)
    
"""HOMEWORK to print ODD or EVEN number"""
# n = int(input("Enter any number : "))
# def cal_even(n):
#     if n % 2 == 0:
#         print("EVEN")
#     else:
#         print("ODD")
#         return n
# cal_even(n)

""" RECURSION """
'''PRINT NUMS 5 TO 1 USING RECURSION'''
# def show(n):
#     if n == 0:     <----   the condition which stops the recursion called "BASE CASE"
#         return
#     print(n)      # this is called Recursive function 
#     show(n-1)
# show(5)

"""Waf to print factorial using recursion"""
# def cal_fact(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return cal_fact(n-1)*n
# print(cal_fact(5))

"""Wa recursive function to calc the sum of first n natural nums"""
# n = int(input("Enter any number: "))
# def cal_sum(n):
#     sum = 0
#     if n == 0:
#         return 0
#     sum += n
#     return cal_sum(n-1) + n
# print(cal_sum(n))

""" PRINT A LIST USING RECURSION"""
# list = [1,2,3,4,5,6,7]
# def cal_list(list,idx = 0):
#     if (idx == len(list)):
#         return
#     print(list[idx])
 #     cal_list(list,idx+1)
# cal_list(list)

""" PRINT YOUR NAME USING RECURSION """
# name = "CHANDAN BISHT"
# i = 1
# def print_name(name):
#     global i
#     if i == 10:
#         return
#     print(name)
#     i = i+ 1
#     print_name(name)
# print_name(name)

""" Remember The Name Gaurav Pandey !!"""
# name = "GAURAV PANDEY"
# i = 1
# def print_name(name):
#     global i
#     if i == 1000:
#         return
#     print(name)
#     i = i+ 1
#     print_name(name)
# print_name(name)