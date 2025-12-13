a={"milk":20,"fruit":30,"veg":45,"meat":100}
# if 0>1:
#    print("Yeah 1 is greater than 0")
# else:
 #   print("if the condition in the if fails then the else will be executed")
val=input()
if val in a:
    print(val,a[val])
else:
    print(val," value is not available")