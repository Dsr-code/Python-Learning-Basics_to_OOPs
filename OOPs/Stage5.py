# class Flyable:

#     def fly(self):
#         print(f"Can fly")

# class Swimmable:

#     def swim(self):
#         print(f"Can swim")


# class Duck(Flyable,Swimmable):
#     pass


# d = Duck()
# d.fly()
# d.swim()

#------------------------------------------------------------------------------------

# class A:

#     def hello(self):
#         print("hello A")

# class B:

#     def hello(self):
#         print("hello B")


# class C(A,B):
#     pass


# c = C()
# c.hello()
# print(C.mro())


#------------------------------------------------------------------------------------


# class Vehicle:
#     company = "Honda"

#     def info(self):
#         print(f"Vehicle company is {self.company}")

# class Car(Vehicle):
#     def carType(self):
#         print("This is a car")

# class Bike(Vehicle):
#     def bikeType(self):
#         print("This is a bike")


# c = Car()
# b = Bike()


# c.info()
# c.carType()

# b.info()
# b.bikeType()


# ------------------------------------------------------------------------------------

# class Animal:
#     def info(self):
#         print("This is an animal class")

# class Dog(Animal):
#     def infoDog(self):
#         print("This is dog")
    

# class Cat(Animal):
#     def infoCat(self):
#         print("This is an cat")
    

# class Pet(Dog,Cat):
#     def infoPet(self):
#         super().info()
#         self.infoDog()
#         self.infoCat()
#         print("Pet")

# p = Pet()    
# p.infoPet()

# print(Pet.mro())


# #------------------------------------------------------------------------------------


# class LivingBeings:
#     def alive(self):
#         print("Breathe")

# class Human(LivingBeings):
#     def think(self):
#         print("Can Think")

# class Male(Human):
#     def father(self):
#         print("Male")

# class Female(Human):
#     def mother(self):
#         print("Female")

# class Child(Male, Female):
#     def info(self):
#         print("Child")

# boy = Child()
# boy.alive()
# boy.think()
# boy.father()
# boy.mother()
# boy.info()

# print(Child.mro())