# with open("hello.txt", 'w') as f:
#     f.write("Hello World")

#-----------------------------------------------------------------------------


# with open("hello.txt", 'r') as f:
#     content = f.read()
# print(content)


#-----------------------------------------------------------------------------

# with open('hello.txt', 'a') as f:
#     f.write("\npython is awesome")

#-----------------------------------------------------------------------------

# with open('numbers.txt', 'w') as f:
#     for i in range(1,11):
#         f.write(str(i))
#         f.write("\n")
        

# with open('numbers.txt', 'w') as f:
#     for i in range(1,11):
#         print(i,file=f)
        

#-----------------------------------------------------------------------------

# with open('numbers.txt', 'r') as f:
#     content = f.read()
#     print(content)

# with open('numbers.txt', 'r') as f:
#     sum = 0
#     for line in f:
#         sum+= int(line)
#     print(sum)


#-----------------------------------------------------------------------------

# with open('Students.txt','r') as f:
#     marks = []
#     name = []
#     while True:
#         data = f.readline()
#         # print(data)
#         new = data.split(' ')
#         if data:
#             name.append(new[0])
#             marks.append(int(new[1]))
#         else:
#             break
            

#     for i in marks:
#         if i == max(marks):
#             index = marks.index(i)
    
#             print(name[index],":", i)
        

#-----------------------------------------------------------------------------


# with open('Student.txt', 'a') as f:
#     while True:
#         name = input("Enter the name: ")
#         if name == "quit":
#             break
#         marks = int(input("Enter the marks of student: "))

#         print(name, marks, file=f)
        

#-----------------------------------------------------------------------------

# with open('data.csv','w') as f:
#     print("Ayush",22, 80, sep=(','), file=f)
#     print("Rohit",23, 70, sep=(','), file=f)
#     print("David",24, 60, sep=(','), file=f)
#     print("Sekhar",21, 50, sep=(','), file=f)
#     print("Devdeep",20, 90, sep=(','), file=f)

# with open('data.csv','r') as f:
#     for content in f:
#         print(content)

######### using module
# import csv

# with open('data.csv', 'r') as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)  # har row ek list mein aati hai


#-----------------------------------------------------------------------------


# with open('notes.txt','r+') as f:
#     while True:
#         value = input("How can I help you....: ")
#         if value == 'quit':
#             break
#         elif value == "add":
#             note = input("Add your Note: ")
#             print(note, file=f)
#         elif value == "view":
#             f.flush()
#             f.seek(0)
#             for line in f:
#                 print(line)


#-----------------------------------------------------------------------------

# with open('file1.txt', 'r') as f:
#     data = f.read()
#     # print(data)

# # print()

# with open('file2.txt', 'r') as f:
#     data2 = f.read()
#     # print(data2)

# new1 = data.split('\n')
# print(new1)
# new2 = data2.split('\n')
# print(new2)

# with open('merged.txt','w') as f:
#     s1 =set(new1)
#     s2 =set(new2)
#     s1.update(s2)
#     # print(s1)
#     for i in s1:
#         f.write(i)
#         f.write('\n')

############# if you want to maintain order then 

# seen = []
# with open('merged.txt', 'w') as f:
#     for line in new1 + new2:  # dono lists merge karo
#         if line not in seen:
#             seen.append(line)
#             f.write(line + '\n')
