# class OnePiece():
#     name = "Monkey D Luffy"
#     occupation = "Pirate"
#     bounty = "1,50,000,000"

#     def info(self):
#         return (f"{self.name} is {self.occupation} who has a bounty of {self.bounty}")
    
# Luffy = OnePiece()

# print(Luffy.name)
# print(Luffy.occupation)
# print(Luffy.bounty)
# print(Luffy.info())

'''Here we were using manual technique to initialise objects from the class and using them as an instance of the same class
But now we will use a special method called constructor method to initialise class objects'''

# class Character:
#     def __init__(self, name, age, gender):
#         self.name = name
#         self.age = age
#         self.gender = gender

#     def info(self):
#         print (f"{self.name} is a {self.gender} Character of {self.age}")
    
# Luffy = Character("LUFFY",22,"male")
# (Luffy.info())
# Zoro = Character("Ronoroa Zoro",25,"male")
# (Zoro.info())

'''Instances are the specific objets created from the very class and used
Classes are the blueprints
While Objects are the instances made from the blueprints'''

''' WE can also write like this:'''

# Zoro.info()

'''or'''

# Character.info(Zoro)

''' Instance Variables are the variables that are created at the instance and only workd for Instance objects
While class variables are the variables that are associated with the class and can be overwriten for Instance objects during the initialisation'''


# class Employee:
#     comapnyName = "Google"
#     noOfEmployee = 0
#     '''Here companyName and noOfEmployee is a class variable'''
#     def __init__(self, name):
#         self.name = name
#         self.salary_raise = 0.02
#         Employee.noOfEmployee += 1
#         '''WE cannot directly call the class variable in the class method unless we specify the class of the variable
#          This will increase the number of Employee each per object(employee) addition'''


#     def info(self):
#         print (f"{self.name} works in {self.comapnyName} with a total of {self.noOfEmployee} employee and a salary hike percentage of {self.salary_raise}")
    
    
# Devdeep = Employee("Devdeep")
# Devdeep.salary_raise = 0.5
# '''salary_raise is a instance variable'''
# (Devdeep.info())
# Rishi = Employee("Rishi")
# Rishi.info()

''' We have some methods and attributes that helps us for object introspection
We are given with a class and want to use it but before hand we want to know about the class and object use can use dir(),help(), __dict__'''


# class Employee:
#     comapnyName = "Google"
#     noOfEmployee = 0
#     '''Here companyName and noOfEmployee is a class variable'''
#     def __init__(self, name):
#         self.name = name
#         self.salary_raise = 0.02
#         Employee.noOfEmployee += 1
#         '''WE cannot directly call the class variable in the class method unless we specify the class of the variable
#          This will increase the number of Employee each per object(employee) addition'''


#     def info(self):
#         print (f"{self.name} works in {self.comapnyName} with a total of {self.noOfEmployee} employee and a salary hike percentage of {self.salary_raise}")
    
# Devdeep = Employee("Devdeep")
# Devdeep.salary_raise = 0.5

# print(dir(Devdeep))
'''This will list all the methods and attributes that can be applied to the object'''

# print(help(Devdeep))
# print(help(type(self)))
'''This will help us to understand about the class and the methods present in it'''

# print(Devdeep.__dict__)
''' This prints all the variable of the class with their associated values in a dictionary format'''