# One line alternative for if-else
age = 20
status = "Adult" if age>18 else "Minor"
print(status) # Adult

# WALRUS OPERATOR(:=)
if (n := len("Python")) > 5:
    print(n)
else : 
    (print("Less than 5"))
