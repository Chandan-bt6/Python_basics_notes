""" OOPS """
"""CLASS & OBJECT IN PYTHON """

# class students :
#     name = "CHANDAN BISHT"      # this is the class

# s1 = students()
# print(s1.name)                  # creating a object or intances

""" -- INIT-- FUNCTION """
""" CONSTRUCTOR """
# class student:
#     def __init__(self,fullname):
#         self.name = fullname
# s1 = student("Chandan Bisht")     
# print(s1.name)   
# s2 = student("Karan")
# print(s2.name)
# s3 = student("Arjun")       # the data that stores inside the class is called " ATTRIBUTES"
# print(s3.name)              # Here variable name is the Attribite


"""PRINT MULTIPLE VALUES USING CONSTRUCTOR """
# class student:
#     def __init__(self,name,marks):
#         self.name  = name
#         self.marks = marks
# s1 = student("Chandan Bisht",float(98.87))
# print(s1.name,"=",s1.marks,end= "")
# print("%")
# s2 = student("Anamika", int(87))
# print(s2.name,"=",s2.marks,end = "")
# print("%")

""" METHODS """
# class student():
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def get_avg(self):
#         sum = 0
#         for i in self.marks:
#             sum = sum + i
#             print("name = ",s1.name,)    
# s1 = student("Karan",[99,97,98])
# s1.get_avg()

"""EXAMPLE FOR INATANCE AND CLASS VARIABLE"""
# class dog:
#     species = "German steford"          # class variable
#     def __init__(self,name,age):         # instance variable
#         self.naam = name
#         self.umra = age
# dog1 = dog("Tommy",10)
# print(dog1.naam,dog1.umra)
# dog2 = dog("Jimmy", 9)
# print(dog2.naam,dog2.umra)

# dog.species = "Cannien"
# print(dog.species)


        



   
