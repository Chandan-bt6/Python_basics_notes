"""LOOPS IN PYTHON"""

'''01 WHILE LOOP'''
# a = "hello world"
# i = 1
# while i <=3:
#     print(a)
#     i += 1                          # Here 'i' is called iterator
#     print("Number of counts",i)     # number of repeatation is called iteration

"""PRINT NUMBERS FROM 1 TO 10"""
# i = 1       # ITERATOR INNITIALIZE FROM 1
# while i<=10:     
#     print(i)
#     i += 1

"""PRINT NUMBERS FROM 10 TO 1 """
# i = 10      # ITERATOR INNITIALIZE FROM 10
# while i>=1:     
#     print(i)
#     i -= 1

""" PRACTICE QUESTIONS """
''' 01 PRINT NUM FROM 1 TO 100'''
# i = 1
# while i<=100 :
#     print(i)
#     i += 1
# print("\nREVERSE :-\n")

''' 01 (ii).PRINT NUM FROM 100 TO 1'''
# i = 100
# while i>=1 :
#     print(i)
#     i -= 1

''' 02.PRINT MULTIPLICATION TABLE OF NMBER n'''
# n = int(input("Enter any number : "))
# i = 1
# while i<=10:
#     a = n*i 
#     print(a)
#     i += 1

'''03 (i).PRINT GIVEN NUMBERS USING LOOP'''
# [1,4,9,16,25,36,49,64,81,100]
# i = 1
# while i<=10 :
#     a = i*i
#     print(a)
#     i += 1

'''03 (ii).SEARCH FOR NUMBER X IN THIS TUPPLE USING LOOP'''
# (1,4,9,16,25,36,49,64,81,100)
# nums = (1,4,9,16,25,36,49,64,81,100)
# x = 36
# i = 0
# while i < len(nums) :
#     if(nums[i]==x):
#         print("Found at index => ",i)
#     i += 1
    
"""BREAK & CONTINUE KEYWORDS"""
# i = 0
# while i<=5:
#     if(i==3):
#         i += 1
#         continue    # skips coming lines when codition becomes true
#     print(i)
#     i += 1

'''SKIP EVEN NUMBERS FROM 1 TO 10'''
# i = 1
# while i <= 10:
#     if(i % 2 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1

""" FOR LOOP """
# we can perform loop in lists, tuples & strings 
# list = [1,2,3,4,5,6,7]
# for num in list:
#     print(num)
# else:
#     print("END")

'''FOR STRINGS'''
# str = "Chandan bisht"
# for c in str:

#     if(c == "n"):
#         print("found")
#         break       # loop not completed due to this break keyword
#     print(c)
# else:
#     print("END")    # here else statement will not be printed because loop is not completed

""" PRACTICE QUESTIONS """
''' 01 PRINT THE FOLLOWING NUMS USING LOOP'''
# nums = [1,4,9,16,25,36,49,64,81,100]
# for val in nums :
#     print(val)

''' 02 SEARCH FOR A NUM X IN GIVEN TUPLE USING LOOP '''
# nums = (1,4,9,16,25,36,49,64,81,100,36)
# x = 36
# idx = 0
# for val in nums:
#     if(val == x):
#         print("FOUND AT INDEX : ",idx)
#     idx += 1
   
"""RANGE ()"""
"""METHOD 01."""
# list = range(5)
# print(list[0])
# print(list[1])
# print(list[2])
# print(list[3])
# print(list[4])      # THIS IS METHOD TO PRINT NUMBERS INCLUDED IN RANGE FUNCTION

"""  02.PRINT USING FOR LOOP  """
# for a in range(10):
#     print(a)

"""PRACTICE QUESTIONS  USING FOR & RANGE"""
''' 01.PRINT NUMBERS FROM 1 TO 100'''
# for i in range(1,101):
#     print(i)

''' 02.PRINT NUMBERS FROM 100 TO 1 '''
# for i in range(100,0,-1):
#     print(i)

'''03.PRINT THE MULTIPLICATION TABLE OF A NUMBER n '''
# n = int(input("Enter any number : "))
# for i in range(1,11,1):
#     print(n*i)

""" PASS STATEMENT """
# for i in range(1,5):
#     pass                        # LEAVING THIS PLACE WILL WRITE THIS CODE IN FUTURE
# print("MY NAME IS CHANDAN BISHT")     # DOING SOME OTHER USEFUL WORK

"""SOME MORE PRACTICE QUESTIONS"""
'''01. FIND SUM OF 1ST N NUMBERS USING WHILE'''

# n = int(input("Enter any number: "))
# i = 0
# sum =0
# while i<=n:
#     sum = sum + i
#     i += 1

# print("The sum is => ",sum)

'''02.FIND THE FACTORIAL OF 1ST n NUMBERS USING FOR'''
# n = int(input("Enter any number: "))
# a = 1

# for i in range(n,0,-1):
#     a = a*i
# print("Factorial is : ",a)

""" PRINT ALL ARMSTRONG NUMBERS """
# for i in range(154):
#     num = i
#     result = 0
#     n = len(str(i))
#     while i != 0:
#         digit = i % 10
#         result = result + digit ** n
#         i = i//10
#     if num == result:
#         print(num)

"""PATTERN PRINTING"""
'''01 (i)'''
# n = int(input("Enter the num of rows:" ))             1
# for i in range(1,n+1):                                1 2
#     for j in range(1,i+1):                    } ==>   1 2 3
#         print(j,end = "")                             1 2 3 4
#     print()                                           1 2 3 4 5
 
'''02 (ii)'''
#n = int(input("Enter the num of rows:" ))              1
# for i in range(1,n+1):                                2 2
#     for j in range(1,i+1):                    } ==>   3 3 3
#         print(i,end = "")                             4 4 4 4
#     print()                                           5 5 5 5 5 

""" 03."""
# n = int(input("Enter the number of rows: "))          
# k = 1                                                 
# for i in range(1,n+1):                                # * 
#     for j in range(1,k+1):            } ==>           # * * *          
#         print("*",end = " ")                          # * * * * *
#     k = k+2
#     print()
   
""" 04 """
# num = int(input("Enter the number of rows: "))
# for i in range(0,num):                         ##       *
#     for j in range(0,num-i-1):                 ##      *  *
#         print(end=" ")                         ##     *  *  *
#     for j in range(0,i+1):                     ##    *  *  *  *
#         print(" *",end="")                     ##   *  *  *  *  *
#     print()

""" 05 """
# num = int(input("Enter the number of rows: "))
# for i in range(0,num):                    ##  @  @  @  @  @
#     for j in range(0,i):                  ##    @  @  @  @
#         print(end=" ")                    ##     @  @  @
#     for j in range(0,num-i):              ##      @  @
#             print(" @",end="")            ##       @
#     print()

""" 06 """
# num = int(input("Enter the number of rows: "))
# for i in range(0,num):
#     for j in range(0,num-i-1):    	        ##              *
#         print(end = " ")                      ##            *   *
#     for j in range(0,i+1):                    ##          *   *   *   
#         print(" *",end = "")                  ##        *   *   *   *
#     print()                                   ##      *   *   *   *   *
# for i in range(0,num):                        ##      *   *   *   *   *
#     for j in range(0,i):                      ##        *   *   *   *    
#         print(end = " ")                      ##          *   *   *
#     for j in range(0,num-i):                  ##            *   *
#         print(" *",end = "")                  ##              *    
#     print()

""" 07 """
# n = 5
# for i in range(1,n):
#     for j in range(1,n-i):
#         print (end = "-")
#     for j in range(1,i):

#         print(" *",end="")
#     print()

"""CHECK THE ARM STRONG NUMBER """

# n = int(input("Enter the number: "))
# s = n
# sum = 0
# c = len(str(n))
# while n!=0:
#     a = n%10
#     sum += a**c
#     b = n//10
#     n = b
# if(sum == s):
#     print("This is the arm strong number!")
# else:
#     print("This is not a arm strong number.. ")

"""PATTERN FOR DIAMOND SHAPE"""

# n = int(input("Enter the number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i<= (n+1)/2:
#              if j == (n//2)+2-i or j == n//2 + i:    
#                 print("*",end = "")
#              else:
#                   print("-",end = " ")
#         else:
#              if j == i-(n//2) or j == (n+1+n//2)-i:
#                  print("*",end = "")
#              else:
#                  print("-",end = " ")
#     print()

  
   