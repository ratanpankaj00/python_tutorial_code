a = 80
b = 5
c = 20
print(a>c>b) # Python supports chained comparison

#Arithmetic operators
print(a+b) #Addition
print(a-b) #Subtraction
print(a*b) #Multiplication
print(a/b) #Division
print(a//b) #FloorDivision(returns a integer value towards negative infinity)
print(a%b) # Provides remainder
print(-a%b) # Provides remainder with inverted sign
print(a**b) # a raise to power b


#Comparison Operators
print(a==b) #equals
print(a>b) #a greater than b
print(a>=b) # a greater than or equal to b
print(a<b) # a less than b
print(a<=b) # a less than or equal to b
print(a!=b) # a not equal to b


#Assignment Operators
a = b #equate a to b (b will remain unchanged)
print(a) #5
a = 80
a += b # add b to a (b will remain unchanged)
print(a) #85
a = 80
a -= b # subtract b from a (b will remain unchanged)
print(a) #75
a = 80
a/=b # divide a by b (b will remain unchanged)
print(a) #16
a = 80
a *= b # multiply a with b (b will remain unchanged)
print(a) #400
a = 80
a %= b # a = a%b and b will... 
print(a) #0

#Logical Operators
print(not a==b) # same as a!=b (not reverses the boolean condition)
print(a>=b and a==b) # 'and' return true iff all conditions are true
print(a>b or a<b) # 'or' returns false iff all conditions are false.
# Precedence of logical operators : not > and > or
