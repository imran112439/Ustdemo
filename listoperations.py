# items=["milk","banana","rice"]
# for item in items:
#     print(item.title())
# values=[2,3,4,5,6]
# sumvalue=0
# for value in values:
#     sumvalue+=value
# print(sumvalue)
# triples=[["imran","san","imsa"],[1,2,3],["a","b","c"]]
# for itemstriple in triples:
#     for i in itemstriple:
#         print(i,end=' ')
    #print()
# for i in range(1,11):
#     print(i)
# print()
# for i in range(5):
#     print(i+1)
# for i in range (2,11,2):
#     print(i)
# name="Mohammad Imran"
# lst=list(name)
# print(name)
# print(lst)
# lst[8]="new"
# print(lst)
# newstring=''.join(lst)
# print(newstring)
# num=list(range(10,101,10))
# print(num)
# squares=[]
# for i in num:
#     square=i**2
#     squares.append(square)
# print(min(squares)) 
# print(max(squares)) 
# numbers=[2,3,1,4,5,6,7,8,9]
# for num in numbers[0:5:2]:
# for num in numbers[5:]:
#     print(num)
# numbers.pop()
# print(numbers)
items=["milk","banana","rice","dates"]
numbers=[1,3,4,5]
# for i in range(len(items)):
#     print(items[i]+" : "+str(numbers[i]))
for items,numbers in zip(items,numbers):
    print(items+":"+str(numbers))
