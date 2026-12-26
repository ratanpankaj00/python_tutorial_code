# A. Unpacking a list or tuple using *
def add(a, b, c):
    return a + b + c
nums = [10 ,20 ,30]
print(add(*nums)) # equivalent to add(10, 20, 30)

# B. Unpacking a dictionary using **
def student(name, age):
    print(name, age)
data = {"name": "Ratan", "age": 18}
student(**data) # equivalent to student(name = "Ratan", age = 18)
''' NOTE:
1. * unpacks an iterable into positional arguments.
2. ** unpacks a dictionary into keyword arguments.
'''

def calculate(a,b):
    return a+b, a-b, a*b # Python returns a tuple here, which can be unpacked.

result = calculate(10, 5)
print(result)
