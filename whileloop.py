# count=0
# while count<10:
#     print("hello my dear")
#     count+=1
#     print(count)
# print("out of loop")



def fire(rounds):
    print("loading the ammo")
    print("fire")
    count=rounds
    while count:
        print("...")
        print("hello")
        count-=1

fire(int(input()))

