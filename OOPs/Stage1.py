# class Dog:
#     species = "Canis familiaris"
#     def __init__(self, name, breed, age):
#         self.name = name
#         self.breed = breed
#         self.age = age

#     def bark(self):
#         print(f"Woof! My name is {self.name}")

#     def info(self):
#         print(f"{self.name} is a {self.breed} of {self.age}years belonging to the species {self.species}")

# rocky = Dog("Rocky","Labrador", 5)
# swetie = Dog("Swetie","Golden", 7)

# # swetie.bark()
# rocky.bark()
# rocky.info()

#--------------------------------------------------------------------------------------------------------------

# class BankAccount:
#     bank_name = "SBI"
#     newCustomer = 0
#     def __init__(self,owner,balance):
#         self.owner = owner
#         self.balance = balance
#         BankAccount.newCustomer += 1

#     def deposit(self):
#         print(f"Amount has been debited to {self.owner}")

#     def withdraw(self):
#         print(f"Amount has been credited from {self.owner}")

#     def totalCustomer(self):
#         print(f"{self.bank_name} has total of {self.newCustomer} customer")

# a = BankAccount("A",500)
# a.deposit()
# a.withdraw()

# a.totalCustomer()

# b = BankAccount("B",1000)
# a.totalCustomer()


#--------------------------------------------------------------------------------------------------------------

# class Student():
#     def __init__(self, name,marks):
#         self.name = name
#         self.marks = marks

#     def average(self):
#         sum = 0
#         for i in self.marks:
#             sum+= int(i)
#         print(sum/len(self.marks))

#     def highest(self):
#         print(f"The highest obtained marks among all subjects is {max(self.marks)}")
        

#     def add_marks(self,mark):
#         self.marks.append(mark)
#         print(f"Marks added {mark}")
        

#     def lowest(self):
#         print(f"The lowest obtained marks among all subjects is {min(self.marks)}")
        

# devdeep = Student("Devdeep",[88,89,90,91,95])
# devdeep.add_marks(97)
# devdeep.average()
# devdeep.highest()
# devdeep.lowest()

#--------------------------------------------------------------------------------------------------------------

# class Calculate:
#     pi = 3.14

#     def __init__(self,radius):
#         self.radius = radius

#     def area(self):
#         print(self.radius * self.radius * Calculate.pi)

#     def perimeter(self):
#         print(2* Calculate.pi * self.radius)



# circle1 = Calculate( 5 )
# circle2 = Calculate( 10 )

# circle1.area()


#--------------------------------------------------------------------------------------------------------------



# class BankAccount:
#     bank_name = "SBI"
#     newCustomer = 0
#     def __init__(self,owner,balance):
#         self.owner = owner
#         self.balance = balance
#         BankAccount.newCustomer += 1

#     def deposit(self,amount):
#         self.balance += amount
#         print(f"{amount} has been debited and Your current amount is {self.balance}")

#     def withdraw(self,amount):
#         if amount > self.balance:
#             print("Insufficient Balance")
#         else:
#             self.balance -= amount
#             print(f"{amount} has been credited from account and your current balance is {self.balance}")

#     def show_balance(self):
#         print(f"Your current balance is {self.balance}")

# acc = BankAccount("David",1000)
# acc.deposit(500)
# acc.withdraw(10000)
# acc.show_balance()



#--------------------------------------------------------------------------------------------------------------

# class Library:
#     total_books = 0
#     books = []
        

#     def add_book(self,name):
#         Library.total_books +=1
#         Library.books.append(name)

#     def remove_book(self,name):
#         Library.total_books -=1
#         Library.books.remove(name)

#     def show_books(self):
#         print(f"Total books are: {Library.total_books}")
#         for i in Library.books:
#             print(i)

# acc =  Library()

# acc.add_book("Harry Potter")
# acc.add_book("hands in machine learning")
# acc.add_book("Python made easy")
# acc.show_books()
# acc.remove_book("Python made easy")
# acc.show_books()

#--------------------------------------------------------------------------------------------------------------

# class Employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

#     def give_raise(self,percent):
#         self.salary += self.salary * (percent/100)
#         print(f"Your salary has been increased to {self.salary} dollars per month")

# devdeep = Employee("Devdeep",1000)
# devdeep.give_raise(10)

# # print(Employee.__dict__)
# print(devdeep.__dict__)


#--------------------------------------------------------------------------------------------------------------


# class Cart:
#     item = {}

#     def add_item(self, name, price):
#         Cart.item[name] = price

#     def remove_item(self, name):
#         del Cart.item[name]

#     def show_cart(self):
#         for key, value in self.item.items():
#             print(f"{key} : {value}")

#     def total(self):
#         sum = 0
#         for key, value in self.item.items():
#             sum += value
#         print(f"Total price of your cart is {sum}")

         

# myCart = Cart()
# myCart.add_item("potato", 30)
# myCart.add_item("mango", 50)
# myCart.total()
# myCart.show_cart()
# myCart.remove_item("potato")
# myCart.show_cart()
# myCart.total()



#--------------------------------------------------------------------------------------------------------------


# class Student:
#     student_info = []
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#         Student.student_info.append(self)

#     def topper(self):
#         top = Student.student_info[0] 
#         for s in Student.student_info:
#             if s.marks > top.marks:   
#                 top = s
#         print(f"{top.name} has highest marks: {top.marks}")

        

# devdeep = Student("Devdeep", 90)
# sekhar = Student("sekhar", 80)
# rohit = Student("rohit", 70)
# David = Student("David", 60)
# rishi = Student("rishi", 90)

# Student.topper(devdeep)