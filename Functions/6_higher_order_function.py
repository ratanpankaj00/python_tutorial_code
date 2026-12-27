# Accepts another function as an argument, or
# returns another function.

def square(x):
    return x * x

def apply(func, value):
    return func(value)

print(apply(square, 5))

# NOTE : Python functions are first-class objects, meaning they can be stored in variables, passed as arguments and returned from other functions.

# CLOSURES
def outer(x):
    def inner(y):
        return x + y
    return inner
add_10 = outer(10)
print(add_10(5))
print(add_10(20))

# DECORATORS

def wrapper(func):
    print("Before function")
    func()
    print("After function")

def greet():
    print("Hello!")

greet1 = wrapper(greet)
greet1()