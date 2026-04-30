# class Animal:
#     def __init__(self,name,sound):
#         self.name = name
#         self.sound = sound

#     def speak(self):
#         print(f"{self.sound}")

# class Dog(Animal):
#     def __init__(self,name):
#         super().__init__(name,"Woof")

#     def speak(self):
#         super().speak()

# d = Dog("Tommy")
# d.speak()

#-----------------------------------------------------------------------------------------------

# class Shape:
#     def __init__(self,color):
#         self.color = color

#     def area(self):
#         return 0

# class Rectangle(Shape):
#     def __init__(self,color, length, breadth):
#         super().__init__(color)
#         self.length = length
#         self.breadth = breadth

#     def area(self):
#         return self.length*self.breadth

# rect = Rectangle("Blue", 5, 4)
# print(rect.area())
# print(rect.color)


#-----------------------------------------------------------------------------------------------

# class Vehicle:
#     def __init__(self, name):
#         self.name = name
    
#     def info(self):
#         print(f"The vehicle is {self.name}")

# class Car(Vehicle):
#     def __init__(self,name,model):
#         super().__init__(name)
#         self.model = model

#     def show_model(self):
#         super().info()
#         print(f"The model is {self.model}")

# class ElectricCar(Car):
#     def __init__(self, name, model, varient):
#         super().__init__(name, model)
#         self.varient = varient

#     def power(self):
#         super().model()
#         print(f"Operates through {self.varient}")

# curvv = ElectricCar("CurvvEV", "S+", "Electricity")
# curvv.power()


#-----------------------------------------------------------------------------------------------

# class Person:
#     def __init__(self, name , age):
#         self.name = name
#         self.age = age


# class Student(Person):
#     def __init__(self, name, age, marks):
#         super().__init__(name, age)
#         self.marks  =  marks

#     def is_Pass(self):
#         # if self.marks >= 40:
#         #     return True
#         return self.marks>= 40

# boy = Student("Devdeep",22, 85)
# print(boy.is_Pass())


#-----------------------------------------------------------------------------------------------

class Employee:
    def __init__(self, name, salary):
        self.name =  name
        self.salary = salary

    def give_raise(self, percent=5):
        bonus = self.salary + (self.salary * percent / 100)
        return bonus

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def give_raise(self):
        percent = 5
        bonus_manager = super().give_raise() + (super().give_raise()* percent/100)
        return bonus_manager

a = Manager("Devdeep", 55000, "cse")

print(a.give_raise())