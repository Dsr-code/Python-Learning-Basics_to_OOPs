# n = int(input("Enter the divident: "))
# n0 = int(input("Enter the divisor: "))

# try:
#     print(n/n0)

# except ZeroDivisionError as e:
#     print(e)

#------------------------------------------------------------------

# n = (input("Enter a number: "))

# if n.isnumeric():
#     print(n)
# else:
#     raise ValueError("Please enter a valid number!")

# try:
#     n = int(input("Enter a number: "))
#     print(n)
# except ValueError:
#     print("Please enter a valid number!")


#------------------------------------------------------------------

# try:
#     with open('hello.txt', 'r') as f:
#         content = f.read()
#         print(content)
# except FileNotFoundError:
#     print("FIle not found")
# finally:
#     print("Program executed successfully")


#------------------------------------------------------------------

# l = [1,2,3]
# n = int(input("Enter the index: "))
# try:
#     print(l[n])
# except IndexError:
#     print("Index out of range!")


#------------------------------------------------------------------

# def validate_age(age):
#     if age<=0:
#         raise ValueError("Age cannot be negative!")
#     else:
#         return age

# try:
#     print(validate_age(-5))
# except Exception as e:
#     print(e)
