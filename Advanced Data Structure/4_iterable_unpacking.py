# Unpacking : unpacking allows you to extract elements from an iterable into individual variables.

# Basic Unpacking : The number of variables must match the number of elements unless starred unpacking is used.
a, b, c = [10, 20, 30]
print(a, b, c) # 10 20 30

# Extended Unpacking(*) : The starred variable always receives a list.
a, *b = [10, 20, 30, 40]
print(a) # 10
print(b) #[20, 30, 40]

*a, b = [10, 20, 30 ,40]
print(a) # [10, 20, 30]
print(b) # 40

a, *b, c = [10, 20, 30, 40, 50]
print(a) # 10
print(b) # [20, 30, 40]
print(c) # 50

# Unpacking in function calls
nums = [10, 20, 30]
def add(a, b, c):
    return a + b + c
print(add(*nums)) # 60

# Dictionary unpacking : If keys overlap, the rightmost dictionary wins.
a = {"name" : "Ratan", "age" : 18}
b = {"city" : "Patna"}
student = {**a, **b}
print(student)

