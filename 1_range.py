# range() generates the sequence of integers. It is commonly used in loops
#Three forms : 
range(4) # generates integers from 0 to 3.
range(1, 6) # generates integes from 1 to 3.
range(4, 10, 2) # will generates integers from 4 to 10 but at step of two. i.e.,4, 6, 8

# Negative Step : 
print(list(range(10, 0, -1)))

r = range(1, 10)
print(type(r))
print(r[3])
print(len(r))

print(list(range(1, 10, 3)))
print(list(range(10, 0, -3)))