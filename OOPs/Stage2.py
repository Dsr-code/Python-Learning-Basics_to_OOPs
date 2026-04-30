# class Bank:

#     def __init__(self,balance):
#         self.__balance = balance

#     def _details(self):
#         print(f"The balance is {self.__balance}")

# acc = Bank(1000)
# print(acc.balance)

# print(acc._Bank__balance)

#--------------------------------------------------------------------------------------

# class Employee:
#     comapny = 'Google'

#     def __init__(self,name):
#         self.name = name

#     @classmethod
#     def changeCompanyName(cls,newCompany):
#         cls.comapny = newCompany

#     def showComapny(self):
#         print(f"{self.name} works in {self.comapny}")
    
# devdeep = Employee("Devdeep")
# devdeep.showComapny()
# print(Employee.comapny)

# devdeep.changeCompanyName("Tesla")
# devdeep.showComapny()
# print(Employee.comapny)


#--------------------------------------------------------------------------------------


# class Employee:
#     comapny = 'Google'

#     def __init__(self,name):
#         self.name = name

#     @classmethod
#     def changeCompanyName(cls,newCompany):
#         cls.comapny = newCompany

#     def showComapny(self):
#         print(f"{self.name} works in {self.comapny}")

#     @staticmethod
#     def calculate_bonus(salary, percent):
#         return salary * percent/100
        
        
    
# devdeep = Employee("Devdeep")
# devdeep.showComapny()
# print(Employee.comapny)

# devdeep.changeCompanyName("Tesla")
# devdeep.showComapny()
# print(Employee.comapny)

# print(devdeep.calculate_bonus(1000,10))


#--------------------------------------------------------------------------------------


# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     @classmethod
#     def fromString(cls,string):
#         name, marks = string.split("-")
#         return cls(name, int(marks))
    
#     def show_marks(self):
#         print(f"{self.name} got {self.marks}")

# devdeep = Student("Devdeep",95)
# devdeep.show_marks()

# god = Student.fromString("God-99")
# god.show_marks()


#--------------------------------------------------------------------------------------

# class Person:
#     def __init__(self,name,city,age):
#         self.name = name
#         self._city = city
#         self.__age = age

# a = Person("A","Shimla",22)

# print(a.name)
# # print(a.city)
# print(a._city)
# # print(a.__age)
# print(a._Person__age)