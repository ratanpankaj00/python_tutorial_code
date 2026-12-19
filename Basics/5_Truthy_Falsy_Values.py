# In Python boolean values are subtype of INTEGER. i.e., False act as 0 whereas True act as 1;
print(isinstance(True, int)) #True
print(isinstance(False, int)) #True

# All empty things and 0 represents flasy value.
print(bool(0))
print(bool(""))
print(bool(0.0))
print(bool(0+0j))
print(bool(([])))
print(bool(None))
print(bool({}))

# If something is entered in it, it will give truthy value.
print(bool("a"))
print(bool("False"))
print(bool({0}))
print(bool([0]))
print(bool(2))
print(bool(0 + 2j))

#Using in the else if ladder

name = ""
if name:
    print("Name exists.")
elif not name:
    print("Name does not exists.")   

#Diffrence between the follwing: !important
print(bool(0 == False))
print(0==False)
print(0 is False) 
print(bool([]==False))

#Exceptional case of none:
x = None
print(x is None)  # True
print(x == None)  # True
