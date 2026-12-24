# accessing elements in TUPLE is just like accessing elements in List.
a = (12, 23, 34, 45, 56, 57)
a[3] = 100 # this will produce TypeError. Comment it
print(a[2])
print(a[0::2])
print(a[::-1]) #Reverse Printing