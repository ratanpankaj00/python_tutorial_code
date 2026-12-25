#Tuples have mainly two methods : count() and index()
a = (23, 12, 2.4, 46, 98, 93, 46, 4, 1, 12, 12)
print(a)
print(a.count(12))
print(a.index(2.4))
print(len(a))

#PACKING AND UNPACKING 
student = "Ratan", 20, "AI" #Packing
name, age, branch = student #Unpacking : Assining different values to the tuple elements
print(name)
print(age)
print(branch)

# Swapping elegently:
x = 2
y = 3
print(x,y)
x, y = y, x #Swapping elegently
print(x,y)

# NOTE: Tuple is immutable but can contains immutable objects such as list. We can modify the list but not tuple.