# setdefault() | update() | 

# A. Set Default : Assign a default value to key which is not yet defined in the dictionary.
d = {"a" : 10, "b" : 20, "c" : 30} 
x = d.setdefault("a", 100)
y = d.setdefault("d", 300)
print(x)
print(y)
print(d)

# B. update() : updates an existing dictionary or inserts new key-value pairs.
d.update({"b":60, "d":90})
print(d)

# C. Dictionary merging using |
a = {"x" : 10, "y" : 20}
b = {"y" : 50, "z" : 20}
c = a | b # or use a |= b
print(c)

