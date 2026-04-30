''' Inheritance is a technique in OOPs that allows child class to use the methods and attributes present in the Parent class'''

# class Employee:
#     def __init__(self,name,id):
#         self.name = name
#         self.id = id

#     def info(self):
#         return f"The ID of {self.name} is {self.id}"

# class Programmer(Employee):
#     def __init__(self,name,id,lang):
#         super().__init__(name,id)
#         self.lang = lang

# devdeep = Employee("Devdeep Singh", 123)
# dev = Programmer("Dev", 12345, "Python")

# print(dev.id)
# print(dev.info())


'''We can Inherit parent class methods with the help of super() keyword and can also be used to call parent class constructor'''

# class Shape:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def area(self):
#         return (self.x * self.y) 

# rect = Shape(4,5)
# print(rect.area())

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
#         super().__init__(radius,radius)

#     def area(self):
#         return (3.14 * super().area())

# c = Circle(5)
# print(c.area())

'''The above example is a perfect example of how method overriding works, we have a method same present in it's parent class, instead of re writing the same method of the class we used super() keyword and override tha method'''


'''Single inheritance is simply what we seen earlier that is one class is inhertied by another one, class Programmer(Employee)'''

''' Multilevel Inheritance is when once class is inherited by another and then that class is also inherited by another class'''


# class ElectronicDevice:
#     def power_on(self):
#         print("Device is now ON.")


# class MobileDevice(ElectronicDevice):
#     def connect_to_network(self):
#         print("Connected to a cellular network.")


# class Smartphone(MobileDevice):
#     def install_app(self, app_name):
#         print(f"Installing {app_name} from the App Store.")


# my_phone = Smartphone()

# my_phone.power_on()            
# my_phone.connect_to_network()    
# my_phone.install_app("Spotify") 

'''Multilevel Inheritance using super()'''

# class Animal:
#     def __init__(self, name):
#         self.name = name

# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name)
#         self.breed = breed

# class IsPet(Dog):
#     def __init__(self, name, breed, pet):
#         super().__init__(name, breed)
#         self.pet = pet


# mypet = IsPet("Tommy", "Labrador", True)

# print(mypet.name)  
# print(mypet.breed) 
# print(mypet.pet)   


'''Multilevel Inheritance with super() keyword'''