# Hash function takes an object and produces an integer called its hash value.
print(hash(100)) # Works
print(hash("Python")) # Works
print(hash((1, 2, 3))) # Works

# print(hash([1, 2])) # TypeError
# print(hash({1, 2})) # TypeError

'''
An object is hashable if : 
    1. It has a value that remain constant during its lifetime.
    2. It can be compared for equality with other objects.

e.g., int, float, bool, str, frozenset, tuple(if all elements are hashable) are hashable.
e.g., list(mutable), dict(mutable) and set(mutable) are not hashable.
'''

# Why do dictionaries and sets need hashing? Python uses hashing to efficiently locate dictionary keys and set elements.
student = { 
    "name": "Ratan",
    "age": 18
}
print(student["name"])

# equal objects must have equal hash.
a = 10
b = 10
print(a == b)
print(hash(a) == hash(b))

# NOTE: Any hashable item can be used as dictionary key.