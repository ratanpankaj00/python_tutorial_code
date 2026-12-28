students = [
    ("Aman", 85),
    ("Riya", 92),
    ("Rahul", 76),
    ("Neha", 92)
]
result = sorted(students, key=lambda x: x[1]) #key species which value should determine the sorting order.
print(result)

result2 = sorted(students, key=lambda x: x[1], reverse=True) # Sorts marks in descending order.

# Multiple sorting criteria : 
result = sorted(students, key=lambda x: (-x[1], x[0])) # -x[1] sorts marks in descending order. x[0] sorts names in ascending alphabetical order.

scores = {"Aman" : 85, "Riya" : 92, "Rahul" : 76}
result = sorted(scores.items(), key=lambda x:x[1])
print(result)

# What is stable sorting?
# Ans. - Python sorting is stable. If two elements have equal sorting keys, their original relative order is preserved. This is useful when performing multiple successive sorts.
