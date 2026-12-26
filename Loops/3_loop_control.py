# break - immediately terminates the nearest enclosing loop.
for i in range(1,6):
    if i == 3:
        break
    print(i)
print()

# continue - skips the current iteration and 
for i in range(1,7):
    if(i == 5):
        continue
    print(i)

# pass - Does absolutely nothing. It is a placeholder used when Python requires a statement syntactically, but you haven't implemented the logic yet.

for i in range(5):
    if i == 2:
        pass
    print(i)