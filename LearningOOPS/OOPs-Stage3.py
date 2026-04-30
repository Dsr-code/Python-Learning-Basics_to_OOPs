''' Magic / Dunder Methods in OOPs python are the methods that are not directly called but rather invoked when the condition satifies
like the __init__() method which is not called but whenever an object is initialised the method is invoked automatically called
There are methods like __str__(), __len__(), __repr__(), __del__(), __exit__()'''

''' Operator Overloading allows you to change the behaviour of the built-in functions of python like (+,-,*,/,==) when used with custom objects
like __add__(), when we call the function (a+b) python internally looks for a.__add__(b)'''

# class Point:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         return Point(self.x + other.x, self.y + other.y)


# p1 = Point(2,4)
# p2 = Point(3,5)

# print(p1 + p2) # This will return an object address as there is nothin to repesent the object in string format

# To fix this we will use __str__() function


class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"{self.x} + {self.y}"

p1 = Point(2,4)
p2 = Point(3,5)

print(p1 + p2)