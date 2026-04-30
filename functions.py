# def greet(name):
#     print(f"Hello, {name}!")

# greet("Devdeep")

#----------------------------------------------------------------------------

# def add(a,b):
#     return a+b

# print(add(5,5))


#----------------------------------------------------------------------------

# def  calculator(a,b,op):
#     if op == "+":
#         return a+b
#     elif op == "-":
#         return a-b
#     elif op == "*":
#         return a*b
#     elif op == "/":
#         return a/b
    
#     else:
#         print("Choose a valid operator")

# print(calculator(10,5,"/"))
# print(calculator(10,5,"*"))
# print(calculator(10,5,"-"))
# print(calculator(10,5,"+"))


#----------------------------------------------------------------------------

# def greet(name = "Stranger"):
#     print(f"Hello, {name}!")

# greet()


#----------------------------------------------------------------------------

# def sum(*value):
#     total = 0
#     for i in value:
#         total += i
#     return total

# print(sum(1,2,3,4,5))


#----------------------------------------------------------------------------


# def info(**dict):
#     for key,value in dict.items():
#         print(key, ":", value)



# info(name='Ali', age=20, city='Delhi')


#----------------------------------------------------------------------------

# def is_prime(n):
#     prime = True
#     for i in range(2,n-1):
#         if n%i ==0:
#             prime = False
#             break
            
#     if prime:
#         print("True")
#     else:
#         print("False")

# is_prime(18)



#----------------------------------------------------------------------------

# li = [("Ali", 85), ("Sara", 92), ("John", 78), ("Priya", 95)]

# def listSort(*li):
#     new = []
#     tupToList = []
#     marks = []
#     for i in li:
#         marks.append(i[1])

#     for i in li:
#         tupToList.append(i)

#     total = len(li)
#     for i in range(total):
#         max_marks = max(marks)
#         index = marks.index(max_marks)
#         new.append(tupToList[index])
#         tupToList.remove(tupToList[index])
#         marks.remove(marks[index])
#     return new

# # tup = tuple(li)
# print(listSort(*li))

##### now using only lamda function


# li = [("Ali", 85), ("Sara", 92), ("John", 78), ("Priya", 95)]

# li.sort(key=lambda x: x[1], reverse=True)
# print(li)



#----------------------------------------------------------------------------



# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n * factorial(n-1)

# print(factorial(5))


#----------------------------------------------------------------------------

# def fibo(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return fibo(n-1) + fibo(n-2)


# for i in range(10):
#     print(fibo(i))
# print(fibo(10))

