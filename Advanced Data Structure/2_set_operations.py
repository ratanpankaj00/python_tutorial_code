a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.issubset(b)) #false
print(a.issuperset(b)) #false
print(a.isdisjoint(b)) #false

print(a <= b) # Checks subset
print(a >= b) # Checks Superset
