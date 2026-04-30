# tup = (10, 20, 30, 40, 50)

# print(tup[2])
# print(tup[-1])

#---------------------------------------------------------------------

# tup = (1, 2, 3, 2, 4, 2, 5)

# print(tup.count(2))


#---------------------------------------------------------------------

# tup = ("apple", "banana", "mango")

# print(tup.index("banana"))


#---------------------------------------------------------------------

# tup = (5, 3, 8, 1, 9, 2)

# print(max(tup))
# print(min(tup))


#---------------------------------------------------------------------

# tup1 = (1, 2, 3)
# tup2 = (4, 5, 6)

# tup = tup1 + tup2
# print(tup)


#---------------------------------------------------------------------

# tup = (1, 2, 3, 4, 5)
# print(tup[::-1])


#---------------------------------------------------------------------

# tup = (1, 2, 3, 4, 5)
# eventup = tuple(i for i in tup if i%2==0)
# print(eventup)


#---------------------------------------------------------------------

# tup = ((1, 2), (3, 4), (5, 6))

# sum = 0
# for i in tup:
#     for j in i:
#         sum+= j
# print(sum)


#---------------------------------------------------------------------

# tup = (3, 1, 4, 1, 5, 9, 2, 6, 5, 3)

# temp = list(tup)
# # print(type(temp))
# uniqueTup = []

# for i in temp:
#     if i not in uniqueTup:
#         uniqueTup.append(i)
# # print(uniqueTup)

# unique= tuple(uniqueTup)
# print(type(unique),unique)


#---------------------------------------------------------------------

# students = (("Ali", 85), ("Sara", 92), ("John", 78), ("Priya", 95))

# marks = []     #student items type casted into list
# final = []     #list that will store the final value

# for i in students:
#         marks.append(i)

# print(marks)

# num = []   # list holding only the marks of the students

# for i in marks:
#     num.append(i[1])

# total = len(marks)
# for i in range(total):
#     max_marks = max(num)
#     index = num.index(max_marks)
#     final.append(marks[index])
#     marks.remove(marks[index])
#     num.remove(num[index])

# finalTuple = tuple(final)


# # print(num)
# print(finalTuple)