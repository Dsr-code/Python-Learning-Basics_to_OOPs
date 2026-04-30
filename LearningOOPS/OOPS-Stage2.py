''' Access modifiers in python OOPs is a technique to implement variable into cateogaries like Public, Private, Protected
Public - simple naming convention, accessible form anywhere and mostly used
Protected - the variable name starts from _, and can be accessed by the class and sub classes
Private - the variable name should start form __, and cannot be directly accessed but can be accessed indirectly by name mangling i.e, _ClassName__variableName and can be accessed by the class only'''

# class Player:
#     def __init__(self,name,sports):
#         self.name = name
#         self.sports = sports

#     def info(self):
#         print(f"{self.name} is a {self.sports} player")

# devdeep = Player("Devdeep", "Chess")
# khushi = Player("Khushi", "Carrom")
# abhishek = Player("Abhishek", "Cricket")

# devdeep.info()



#---------------------------------------------------------------------------------------------------------------------------------------


# class Player:
#     def __init__(self,name,sports):
#         self._name = name
#         self._sports = sports

#     def _info(self):
#         print(f"{self._name} is a {self._sports} player")

# devdeep = Player("Devdeep", "Chess")
# khushi = Player("Khushi", "Carrom")
# abhishek = Player("Abhishek", "Cricket")

# devdeep._info()

''' Here we use self._variable name instead of the direct variable or class name'''


#---------------------------------------------------------------------------------------------------------------------------------------


# class Player:
#     def __init__(self,name,sports):
#         self.__name = name
#         self.__sports = sports

#     def _info(self):
#         print(f"{self.__name} is a {self.__sports} player")

# devdeep = Player("Devdeep", "Chess")
# khushi = Player("Khushi", "Carrom")
# abhishek = Player("Abhishek", "Cricket")

# devdeep._info()
# print(devdeep.__name)
# print(devdeep._Player__name)

''' Here we use self.__variable name instead of the direct variable'''



#---------------------------------------------------------------------------------------------------------------------------------------

''' static method and class method in OOPs Python
Static Methods are the methods which do not take the instance as an argument, it is more like a normal function associated with a class so the shipment can be more easy and reduce confusions
Class Methods are the methods which do take arguments but rather than instance it takes class as an argument which helps to change class attributes
both class and static methods are initialised with the help of decorators'''

# class Employee:
#     company = 'Apple'

#     def info(self):
#         print(f"{self.name} works in {self.company}")

#     @classmethod
#     def changeComapny(cls,comapnyName):
#         cls.company = comapnyName

#     @staticmethod
#     def add(a,b):
#         return a+b

# devdeep = Employee()
# devdeep.name = "Devdeep"

# devdeep.info()
# print(Employee.company)

# devdeep.changeComapny('Tesla')
# devdeep.info()
# print(Employee.company)

# print(Employee.add(5,6))



#---------------------------------------------------------------------------------------------------------------------------------------



''' Class methods are also used as an alternative constructor marking them as one of their best advantages'''

# class Employee:

#     def __init__(self,name,company):
#         self.name = name
#         self.company = company

#     @classmethod
#     def fromString(cls,string):
#         name , company = string.split('-')
#         return cls(name,company)

#     def info(self):
#         print(f"{self.name} works in {self.company}")

# devdeep = Employee("Devdeep-Apple")
'''This will raise a typeError as missing 1 required positional argument but the format of the data is in this form "Devdeep-Apple" that is "EmployeeName-CompanyName"
 We can can the format of the connstructor(__init__) but then it will not accept the conventional method of instance initialisation, so we can create an alternative constructor which can accept data in this format too with the help of class method'''

# devdeep = Employee.fromString("Devdeep-Apple")
# print(devdeep.name)
# print(devdeep.company)

# NOTE- Instance methods are the methods that takes self as an argument, These are the most common yet useful methods present inside the class and can use class attributes 