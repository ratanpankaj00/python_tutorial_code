#Python do not require to declare a return type.
def greet():
    print("Hello")

greet()
greet()

# def function_name(parameters):
#     function body
#     return value

# PARAMETERS VS ARGUMENT:
def add(a, b):
    return a+b
result = add(10, 20)
print(result)
#Here 'a' and 'b' are parameters but 10 and 20 are arguments