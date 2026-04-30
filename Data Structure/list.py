l = [10,20,30,40,50]

# print(l[2],l[-1])
# ----------------------------------------------------------------
# mid = int(len(l)/2)

# if len(l)%2 !=0:
    
#     print(l[mid])

# else:
#     print(l[mid-1],l[mid])

# ----------------------------------------------------------------

# l.append(60)
# print(len(l))
# index = int(len(l)/2)
# l.insert(index,35)
# # l.pop(0)
# print(l)


# ----------------------------------------------------------------


# l1 = [5, 3, 8, 1, 9, 2]
# l1.sort()
# print(l1)
# l1.sort(reverse=True)
# print(l1)


# ----------------------------------------------------------------


# l2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# for i in l2:
#     if i%2==0:
#         print(i)


# ----------------------------------------------------------------

# li = []
# for i in range(5):
#     n = int(input("Enter the number: "))
#     li.append(n)
#     i+=1

# avg=0
# for j in li:
#     avg+= j

# print(avg/len(li))
# # print(max(li))
# li.sort()
# print(li[-1])


# ----------------------------------------------------------------

# fruits = ["apple", "banana", "mango", "apple", "orange", "banana", "apple"]
# new=[]

# for i in fruits:
#     if i in new:
#         continue
#     new.append(i)

    
# print(new)

# ----------------------------------------------------------------


# fruits = ["apple", "banana", "mango", "apple", "orange", "banana", "apple"]

# new=[]

# for i in fruits:
#     if i in new:

#         continue
#     new.append(i)

# for n in new:
#     count=0
#     for f in fruits:
#         if f == n:
#             count+=1
#     print(n, ":",count)


# ----------------------------------------------------------------

# li=[1, 2, 3, 4, 5]
# dec = []
# l=0
# total =len(li)
# while l <= total:
#     for i in li:
#         if i == max(li):
#             dec.append(i)
#             li.remove(i)
#     l+=1
        
# print(dec)

# print(li)
# print(max(li))


# ----------------------------------------------------------------


# l1 = [1,2,3,4]
# l2 = [4,5,6]

# # l1.extend(l2)
# # print(l1)

# finalList = []
# j=0
# for i in l1:
#     finalList.append(i)
#     if j<= (len(l2)-1):
#         finalList.append(l2[j])
#         j+=1
# print(finalList)



# ----------------------------------------------------------------


# l1 = [1,2,3,4]
# l2 = [4,5,6]
# newList=[]
# count = 0
# for i in l1:
#     newList.append(i)
#     for j in l2:
#         if count<= (len(l2)-1):
#             newList.append(l2[count])
#             count+=1
#             break

# print(newList)


# ----------------------------------------------------------------

# nested = [[1, 2], [3, 4], [5, 6]]
# new=[]
# for i in nested:
#     for j in i:
#         new.append(j)

# print(new)

# cool =[j for i in nested for j in i]
# print(cool)


# ----------------------------------------------------------------

# li = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

# unique = []
# sortedunique = []
# for i in li:
#     if i not in unique:
#         unique.append(i)

# print(unique)
# count = 0
# total = len(unique)
# while count <= total:
#     for j in unique:
#         if j== min(unique):
#             sortedunique.append(j)
#             unique.remove(j)
#     count+=1

# print(unique)
# print(sortedunique)