# Local variables | Global variables | The global keyword | The non-local keyword | LEGB rule

# 1. Local variables: Variables created inside a function are local to that function.
def test():
    x = 10
    print(x)
test()
# x can not be normally be accessed outside test().

# 2. Global Variables: Variables defined outside functions are global. If we alter x inside the function, it will not alter the global x.
x = 100
def test():
    print(x)
test()

# 3. Use 'global' keyword when you want to reassign a global variable inside a function.
y = 100
def test():
    global x
    x = 50
test()
print(x)

# 4. Use 'nonlocal' keyword in nested function to modify a variable belonging to an enclosing function.
def outer():
    x = 10
    def inner():
        nonlocal x
        x = 20
    print(x)
    inner()
    print(x)
outer()
'''
LEGB rule:
1. L - Local: Current function.
2. E - Enclosing: Outer function.
3. G - Global: Module level.
4. B - Built-in: Python built-ins such as sum, len, print.
'''
