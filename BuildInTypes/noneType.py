# Python has a special value called None, representing the absence of value.
x = None
print(x)
print(type(x))
print(x is None)

# NOTE : Common uses
# 1. Initialising variables.
# 2. Representing missing data.
# 3. Functions that don't explicitly return a value.

def greet():
    print("Hello!")
result = greet()
print(result) # None