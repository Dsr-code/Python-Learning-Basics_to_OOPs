''' Multiple is inheritance is an Inheritance technique where one child class has multiple parent class names'''

# class Mother:
#     def __init__(self, name):
#         self.mother_name = name

#     def showMotherName(self):
#         print(f"Mother name is {self.mother_name}")


# class Father:
#     def __init__(self, name):
#         self.father_name = name

#     def showFatherName(self):
#         print(f"Father name is {self.father_name}")


# class Son(Mother, Father):
#     def __init__(self, motherName, fatherName, name):
#         Mother.__init__(self, motherName)
#         Father.__init__(self, fatherName)
#         self.name = name

#     def showName(self):
#         print(f"Father name is {self.name}")

# a = Son("Sita", "Ram", "Kush")

# a.showMotherName()
# a.showFatherName()
# a.showName()




# class Mother:
#     def __init__(self, name):
#         self.Mname = name

#     def showName(self):
#         print(f"The name of the mother is {self.Mname}")


# class Father:
#     def __init__(self, name):
#         self.Fname = name

#     def showName(self):
#         print(f"The name of the father is {self.Fname}")


# class Son(Mother, Father):
#     def __init__(self, mother_name, father_name):
#         Mother.__init__(self, mother_name)
#         Father.__init__(self, father_name)



# a = Son("Sita", "Ram")


# Mother.showName(a)
# Father.showName(a)

'''But what if we call showName method directly thorugh object'''

# a.showName()  # It calls sita as this is the class which was given as an argumentClass to the child class, and to know the method order we use MRO(Method Resolution Order)


# print(Son.mro())

''' Hierarchical Inheritance is an inheritance where one child class is derived from a parent class and the derrived class is then derives one or more classes'''

# class BaseClass:
#     pass

# class Derived1(BaseClass):
#     pass

# class Derived2(BaseClass):
#     pass

# class Derived3(Derived1):
    # pass


''' Hybrid Inheritance is where there are mixture of classes like single inheritance, multiple inheritance etc...'''

# class Base:
#     pass

# class D1(Base):
#     pass

# class D2(Base):
#     pass

# class D3(D1, D2):
#     pass


''' Methods and attributes can be used with the help of MRO and super() and direct calls'''