A = {1,2,3,4,5}
B = {3,6,2,8,9,11}

# Union of two sets : 
U = A | B
print(U)

# Intersection of two sets :
I = A & B
print(I)

#Difference of two sets :
D = A - B
print(D)

# Symmetric difference - elements in either set, but not in both
S = A ^ B
print(S)
print((A|B) - (A&B))

#Set Comprehesion :
squares = {i*i for i in range(1, 6)}
print(squares)