# s = {1, 2, 3, 4, 5}
# s.add(6)
# s.remove(3)
# print(s)

#------------------------------------------------------------

# l = [1, 2, 2, 3, 3, 3, 4, 5, 5]
# print(set(l))


#------------------------------------------------------------

# s = set()

# for i in range(5):
#     s.add(i)
# print(s)


#------------------------------------------------------------

# s1 = {1, 2, 3, 4, 5}
# s2 = {4, 5, 6, 7, 8}

# print(s1.union(s2))
# print(s1.intersection(s2))
# print(s1.difference(s2))
# print(s1)
# print(s2)


#------------------------------------------------------------

# s1 = {1, 2, 3, 4, 5}
# s2 = {4, 5, 6, 7, 8}

# print(s1.symmetric_difference(s2))

# #symmetric difference ka mtlb ye ki dono sets ko merge kro or uss m se dono sets ka jo common h usko minus kro
# #mathematically, (s1)union(s2)-(s1)intersection(s2)


#------------------------------------------------------------

# s1 = {1, 2, 9}
# s2 = {1, 2, 3, 4, 5}

# # print(s1.issubset(s2))

# total = len(s1)
# for i in range(total):
#     v = s1.pop()
#     # print(v)
#     if v not in s2:
#         value= False
#         break
#     else:
#         value=True
        
# print(value)

#------------------------------------------------------------

# students = ["Ali", "Sara", "John", "Ali", "Priya", "Sara"]

# unique = set()
# repeat=set()
# for i in students:
#     if i not in unique:
#         unique.add(i)
#     else:
#         repeat.add(i)

        
# print(unique)
# print(repeat)


#------------------------------------------------------------

# s1 = {1, 2, 3, 4, 5}
# s2 = {4, 5, 6, 7, 8}

# # print(s1.isdisjoint(s2))
# total = len(s1)
# for i in range(total):
#     value = s1.pop()
#     if value in s2:
#         boolean = False
#         break
#     else:
#         boolean = True

# if boolean == True:
#     print("The sets are disjoint sets")
# else:
#     print("The sets are not disjoint sets")

  
#------------------------------------------------------------

# s1 = {1, 2, 3, 4}
# s2 = {3, 4, 5, 6}
# s3 = {5, 6, 7, 8}

# s1s2 = s1.intersection(s2)
# total = (s3.intersection(s1s2))

# if total == set():
#     print("There are no common elements in the following sets")
# else:
#     print(total)

#------------------------------------------------------------

# text = "the quick brown fox jumps over the lazy dog the fox"

# words = text.split(' ')
# unique = set(words)

# count = 0
# for i in unique:
#     count+= 1
# print(count)

# count = 0
# for i in words:
#     count+=1
# print(count)