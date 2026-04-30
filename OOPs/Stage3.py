# class Book:
#     def __init__(self, title,author):
#         self.title = title
#         self.author = author

#     def __str__(self):
#         return f"Book: {self.title} by {self.author}"

#     def __repr__(self):
#         return f"Book('{self.title}', '{self.author}')"

# got = Book("Games of Thrones","George RR Martin")
# hp = Book("Harry Potter","JK Rowling")

# print(got)
# print(repr(got))

#--------------------------------------------------------------------------------


# class Cart:
#     def __init__(self, item):
#         self.item = item

#     def __len__(self):
#         count = 0
#         for i in self.item:
#             count += 1
#         return count

#     # def __len__(self):
#     #     return len(self.item)

# myCart = Cart(["potato", "Biscuit", "Mango", "Watermelon"])

# print(len(myCart))


#--------------------------------------------------------------------------------

# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         return Vector(self.x + other.x , self.y + other.y)

#     def __mul__(self, n):
#         return Vector(self.x * n, self.y * n)

#     def __str__(self):
#         return f"Vector({self.x}, {self.y})"

# v1 = Vector(1,2)
# v2 = Vector(3,4)
# v3 = Vector(2,3)

# print(v1 + v2)
# print(v3 * 3)


#--------------------------------------------------------------------------------

# class MyFile:
#     def __init__(self,line):
#         self.line = line
#         f = open('file.txt', 'w')
#         f.write(self.line)

#     def __del__(self):
#         f = open('file.txt', 'r')
#         f.close()
#         print("File Closed")

# note1 = MyFile("This is a new file made with class named MyFile")

# del(note1)