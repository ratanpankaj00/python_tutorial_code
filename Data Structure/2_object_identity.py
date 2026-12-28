a = [10, 20]
b = a
c = [10, 20]

print(id(a) == id(b)) # True;
print(id(a) == id(c)) # False
print(a == c) # True
print(a is c) # False