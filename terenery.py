# num=10.34
# if num.is_integer():
#     num=int(num)
# print(num)


# num=10.00
# if num.is_integer():
#     num=int(num)
# print(num)

num=10.00
num=int(num) if num.is_integer() else num

print(num)