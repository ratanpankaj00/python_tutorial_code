name = "Ratan"
age = 20
print(f"My name is {name} and my age in {age}")

a = 10
b = 20
print(f"Sum is {a + b}")
print(f"Product is {a*b}")

#FORMATTING DECIMAL PLACES
pi = 3.14159265
print(f"pi upto two decimal places is {pi:.2f}") # Rounds to two decimal places
print(f"pi upto three decimal places is {pi:.3f}") # Rounds to three decimal places

#CHARACTER TESTING METHODS
c = "RATANPANKAJ"
d = "123"
e = "abc123"
f = " "
g = "HELLO"
h = "hello"
print(c.isalpha()) # spaces and numerical values makes isalpha False.
print(d.isnumeric())
print(e.isalnum())
print(f.isspace())
print(g.isupper())
print(h.islower())

# Escape Sequence
print("\"This \tis a \ndemo \\sentence\'.\b.")


# RAW STRING
# A raw string treats backslashes as ordinary characters rather than interpreting as escape sequence.
path = r"C:\RatanPankaj\Videos\Movies\ "
print(path)

#String Concatenation
a = "Python"
b = "Programming"
print(a + " " + b) # Python Programming
print(a,b) # Python Programming
print(a * 3)
# Membership 
print("Py" in a) #True
print("Java" not in a) #True