# sets={1,2,3,4,5,6,7,8,6,7,8,9}
# print(sets)
# sets.add(56)
# print(sets)
# sets.pop()
# print(sets)
# sets.remove(4)
# print(sets)
# sets.discard(7)
# print(sets)
coupons={"www","rrr","iii","sss"}
store={"iii","sss","yyy"}
print(coupons.intersection(store))
print(coupons.union(store))
print(coupons.difference(store))
print(store.difference(coupons))
print(store.symmetric_difference(coupons))
print(coupons.symmetric_difference(store))