import math

a = 10
b = 8

#integer
a = 25
b = -10
c = 0
d = 1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000

#decimal
e = 25.5
f = -4.9
g = 0.0
h = 2.5e3

#floating point precision : Python uses double-precision floating-point numbers (normally IEEE 754 binary64).
print(0.1 + 0.2) #0.30000000000000004
print(math.isclose(0.1+0.2, 0.3))
#Computers represent floating-point numbers in binary. Some decimal fractions, such as 0.1 and 0.2, cannot be represented exactly in binary floating-point.

#Complex Numbers
i = 2 + 4j
j = 3 + 5j
print(i * j)

bool = True #boolean
char = 'a' #string
str = "Hello world" #string


#Conversion
print(isinstance(a, int))
print(isinstance(i, complex))
k = "10.0"
m = float(k)
#l1 = int(k) #This will give error, first convert to float then to int
l2 = int(m)
n = complex(k)

o = 43 + 56j
p = int(o)
q = float(o)
print(k,l,m,n,o,p,q)
