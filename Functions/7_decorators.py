def greet():
    print("Hello!")

#Now I want to execute some additional code before and after greet(), without modifying the original function.
def decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

def greet():
    print("Hello!")

# Calling, Method - 1:
greet = decorator(greet)
greet()

# Calling, Method - 2:
@decorator
def greet2():
    print("Hello!")
greet()

# What if Wrapper accepts argument:
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)
        print("Function finished")
        return result
    return wrapper

@decorator
def add(a, b):
    return a + b

print(add(10,20))

# Practicle example : Execution time message
def announce(func):
    def wrapper(*args, **kwargs):
        print("Executing:", func.__name__)
        result = func(*args, **kwargs)
        print("Execution completed")
        return result
    return wrapper

@announce
def multiply(a,b):
    return a * b

print(multiply(5,4))
