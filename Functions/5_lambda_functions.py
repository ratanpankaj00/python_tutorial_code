# A lambda is a small anonymous function written in a single expression.
# <lambda arguments: expression>

# Normal function : 
def square(x):
    return x * x
print(square(5))

# Equivalent lambda :
squares = lambda x : x*x
print(squares(5))

# Add two numbers : 
sum = lambda a, b : a+b
print(sum(a = 10, b = 20))

# lambda with sorting :
students = [("A", 80), ("B", 95), ("C", 70)]
students.sort(key = lambda x:x[1]) # key tells Python to sort using the second element of each tuple.
print(students)

# NOTE: Lambda functions are restricted to a single expression. Use def for complex logic.