# students = {'name':'Devdeep','age': 22, 'marks':89}

# print(students.get('marks'))
# print(students['marks'])

# print(students.get('city'))
# print(students['city'])

#----------------------------------------------------------------------


# students = {'name':'Devdeep','age': 22, 'marks':89}

# newDetails = {'city':'Jamshedpur','age':23}
# students.update(newDetails)
# print(students)


#----------------------------------------------------------------------

# students = {"Ali": 85, "Sara": 92, "John": 78, "Priya": 95}

# for key,value in students.items():
#     print(key, value)


#----------------------------------------------------------------------


# students = {"Ali": 85, "Sara": 92, "John": 78, "Priya": 95}

# new = []
# for value in students.values():
#     new.append(value)

# for i in new:
#     if i == max(new):
#         index = new.index(i)

# print(new)
# print(index)
# key = list(students)[index]
        
# print(f"{key}:{students[key]}")


#----------------------------------------------------------------------

# words = ["apple", "banana", "apple", "orange", "banana", "apple"]
# countFruits = {}

# tup = tuple(words)
# for i in words:
#     countFruits[i]=tup.count(i)

# print(countFruits)


#----------------------------------------------------------------------

# d1 = {"a": 1, "b": 2, "c": 3}
# d2 = {"b": 20, "c": 30, "d": 40}

# d1.update(d2)
# print(d1)


#----------------------------------------------------------------------

# data = {"name": "Ali", "age": 20, "city": "Delhi", "marks": 85}

# onlyKey = []
# onlyValue = []

# for key,value in data.items():
#     # print(key,value)
#     onlyKey.append(key)
#     onlyValue.append(value)

# print(onlyKey)
# print(onlyValue)


#----------------------------------------------------------------------

# students = {"Ali": 85, "Sara": 92, "John": 78, "Priya": 95}

# final = sorted(students.items(), key=lambda x: x[1], reverse=True) #one liner sorted dictionary which will return a list
# print(final)

# marks = []
# for value in students.values():
#     marks.append(value)

# finalStudents ={}
# total = len(students)
# for i in range(total):
#     for key,value in students.items():
#         if value == max(marks):
#             finalStudents[key] = value
#             break
#     del students[key]
#     marks.remove(value)


# print(marks)
# print(finalStudents)


#----------------------------------------------------------------------

text = "the quick brown fox jumps over the lazy dog the fox"
words = text.split(' ')

finalCount = {}

for i in words:
    finalCount[i] = words.count(i)


print(words)
print(finalCount)