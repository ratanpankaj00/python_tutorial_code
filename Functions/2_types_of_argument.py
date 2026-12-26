# Positional argument | Keyword argument | Default argument | Keyword-only Argument | Positional-only Argument | Variable-length arguments | Variable-length keyword arguments:
# 1. Positional argument - values are assigned according to their position.
def subtract(a, b):
    return a - b
print(subtract(10, 3)) # 7
print(subtract(2, 10)) # -7

# 2. Keyword Argument: Specify the parameter name explicitly.
print(subtract(a = 10, b = 7)) # 3
print(subtract(b = 3, a = 10)) # 3

# 3. Default argument - A parameter can have default value. A default parameter must come generally after a non-default parameters.
def greet(name , message = "Hello"):
    print(message, name)

greet("Ratan") # Hello Ratan
greet("Ratan", "Welcome") # Welcome Ratan

# 4. Keyword-only argument(*): Parameters after *(astrick) must be passed using their names. This features are useful when designing reliable APIs and libraries.
def calculate(a, *, tax):
    return (a + tax)
calculate(100 , tax = 18) # Valid
# calculate(100, 18) # Invalid

# 5. Positional-only Argument(/): Parameters before / must be passed positionally.
def divide(a, b,/):
    return a/b
divide(10, 2) # Valid
# divide(a = 10, b = 2) # Invalid

# 6. Variable-length argument(*args):when we dont know in advance how many positional arguments will be passed.
def add(*args):
    print(args)
    return sum(args)
print(add(10,20,30))

# 7. Variable-length keyword arguments(**kwargs): use when you want to accept an arbitrary number of keyword arguments.
def student(**kwargs):
    print(kwargs)
student(name = "Ratan", age = 18, branch = "AI")

# COMBINED ARGUMENT FORMS:
def display(a, b, *args, city = "Delhi", **kwargs):
    print(a,b)
    print(args)
    print(city)
    print(kwargs)
display(10, 20, 30, 40, city = "Patna", age = 18)
