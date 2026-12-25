d = {"a" : 10, "b" : 20, "c" : 30}
print(d)
print(d.keys()) # dict_keys(['a', 'b', 'c'])
print(d.values()) # dict_values([10, 20,30])
print(d.items()) # dict_items([('a',10), ('b', 20), ('c', 30)])

#Iterating through dictionaries : 2 methods
for key in d:
    print(key,":", d[key])

for key, value in d.items():
    print(key, value)


#MEMBERSHIP
print("a" in d) # True
print(10 in d) # False
# NOTE : in checks keys, not values. To check values:
print(10 in d.values())