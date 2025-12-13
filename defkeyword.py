# def fire(loaded):
#     print("hello funtion")
#     if loaded:
#         print("its loaded")
#         print("firing")
#     else:
#         print("no ammo")
# fire(False)#or
# # fire(loaded=False)


# def fire(loaded):
#     print("hello funtion")
#     while True:
#         if loaded:
#             print("its loaded")
#             print("firing")
#             loaded-=1
#         else:
#             print("no ammo")
#             break
# fire(5)#or
# fire(loaded=False)


# def fire(loaded):
#     print("hello funtion")
#     while loaded:
#         print("its loaded")
#         print("firing")
#         loaded-=1
        
#     else:
#         print("no ammo")
       
# fire(5)


#continue
counter=0
while counter!=6:
    print("start")
    counter+=1
    if(counter%2)!=0:
        continue
    print(counter)
    print("end")