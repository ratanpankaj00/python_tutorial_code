# A dictionaries stores data in key-value pair
student = {
    "name" : "Ratan",
    "age" : 19,
    "branch" : "Artificial Intelligence",
    "cgpa" : 9.58
}

# NOTE : "name" is a key. "Ratan" is its value. key must be unique. Values can be duplicated.

print(student["name"])
print(student.get("cgpa"))
print(student.get("marks"))

# Important difference : 
# student["marks"] -----> raises KeyError if the key doesn't exist.
# student.get("marks") -----> returns None by default.


#Modifying and adding elements(Dictionaries are mutable.)
student["age"] = 20
student["city"] = "Rourkela"

#Removing elements:
student.pop("age") # Removes key and returns its value.
del student["branch"] # Deletes key-value pair 
student.clear() # Removes everything