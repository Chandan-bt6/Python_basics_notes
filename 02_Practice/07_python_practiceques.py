"""ADD TWO NUMBERS"""
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# print(a+b)

"""FIND MAXIMUM NUMBER AMONG FIVE"""
# a = 43
# b = 200
# c = 360
# if a > b>c:
#     print(a,"is maximum")
# elif b>a>c:

#     print(b,"is maximum")
# else:
#     print(c,"is maximum")

"""FACTORIAL"""
# n = int(input("Enter any number: "))
# sum = 1
# for i in range(1,n+1):
#     sum = sum*i
#     n += 1
# print(sum)

"""CHECK RECURSION LIMIT """
# import sys
# sys.setrecursionlimit(800)
# a = sys.getrecursionlimit()
# print(a)

"""SIMPLE EXAMPLE OF RECURSION """
# import sys
# sys.setrecursionlimit(50)             # WE HAVE SET RECURSION LIMIT UPTO 50
# i = 1
# def demo():
#     global i
#     i += 1
#     print("HELLO!",i)
#     demo()                            # HERE THE FUNCTION IS CALLING ITSELF(RECURSION)
# demo()

"""PRINT NUMS 1 TO 10 USING RECURSION"""
# n = int(input("Enter the number:"))
# def rec(n):
#    print(n ,end = "")
#    if n == 1:
#       return
#    rec(n-1)
# rec(n)

"""PRINT YOUR NAME USING RECURSION 10 times """
# n = input("YOUR NAME : ")
# i = 1
# def name(i):
#    print(i,".", n)
#    if i == 10:
#       return
#    name(i+1)
# name(i)
    
        
"""PATTERN """
# n = int(input("Enter the rows: "))
# for i in range(1,n+1):
#    for k in range(i,n+1):
#       print("*",end=" ")
#    print("\n")

"""A simple Python3 code check for even or odd"""


# whether given floating
# point number is even or odd


# # Function to check
# # even or odd.
# def isEven(s) :

#     l = len(s)
 
#     # Loop to traverse
#     # number from LSB
#     dotSeen = False
#     for i in range(l - 1, -1, -1 ) :
        
#         # We ignore trailing
#         # 0s after dot
#         if (s[i] == '0'
#            and dotSeen == False) :
#              continue
 
#         # If it is '.' we will
#         # check next digit and it
#         # means decimal part is
#         # traversed.
#         if (s[i] == '.') :
#             dotSeen = True
#             continue
        
#         # If digit is 
#         # divisible by 2
#         # means even number.
#         if ((int)(s[i]) % 2 == 0) :
#               return True
#         else:
#         	return False      
    
# if __name__ == "__main__":
# # Driver Function
#     s = "100.70"
# if (isEven(s)) :
#     print("Even")
# else :
#     print("Odd")
    
# # This code is contributed
# # by Nikita Tiwari.

"""Reverse the string"""
# str = "Hello"
# print(str[::-1])

"""Check for palindrome"""
# def is_palindrome(s):
#     return s == s[::-1]
# print(is_palindrome("naman"))       # True
# print(is_palindrome("naveen"))      # False

"""Count word frequency in a list"""
# from collections import Counter
# words = ["APPLE","BANANA"]
# print(Counter(words))

"""Swap two variables"""
# a = 10
# b = 11
# print(a,b)
# a,b = b,a 
# print(a,b)

"""Check if number is prime"""
# def prime(n):
#     return n>1 and all(n%i!=0 for i in range(2,int(n**0.5)+1))
# print(prime(20))

"""Count vowels in a string"""
# s = "cHaNdAn bIsHt"
# count = sum(1 for i in s.lower() if i in "aeiou")
# print(count)

"""Flatten a nested list"""
# from itertools import chain
# nsted_list = [[1,2],[3,4]]
# print(list(chain.from_iterable(nsted_list)))

"""Fibbonacci sequence using iteration"""
# n = int(input("Enter any number: "))
# def fibbonacci(n):
#     a,b = 0,1
#     for i in range(n):
#         print(a,end=" ")
#         a,b = b,a+b
# fibbonacci(n)

"""Check if string is palindrome"""
def palindrome(s):
    return s == s[::-1]
s = "ahna"
if (palindrome(s)):
    print("PALINDROME")
else:
    print("NOT PALINDROME")


