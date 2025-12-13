# m=int(input("total: "))
# m=(input("total: "))
# print(type(m))
# if m!=1:
#     print("it is not equal")
# elif m<0:
#     print(m," is greater than 0")
# elif m>=1:
#     print(m," is greater than  or equal to 1")



# total=int(input("total: "))
# discount=0
# if total>=100:
#     discount=10
    
# elif total>=50:
#     discount=5
# print("The total amount is : ",total-discount)





total=int(input("total: "))
discount=0
if total<100 and total>=50:
    discount=5
    
elif total>100:
    discount=10
print("The total amount is : ",total-discount)

