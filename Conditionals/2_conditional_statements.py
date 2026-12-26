marks = 85

if marks >=90:
    print("Ex")
elif marks >=80:
    print("A")
elif marks >= 70:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 50:
    print("D")
else:
    print("Fail")

# Nested if
age = 22
has_id = True

if(age >= 18):
    if has_id:
        print("Entry Allowed")
    else:
        print("ID Required")
else:
    print("Underage")

# Truthy and Falsy values in conditions:

name = "Python"
if name:
    print("Name exists")

items = []
if not items:
    print("List is empty")
