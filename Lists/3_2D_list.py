mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Traversing a 2D list
for i in mat:
    for j in i:
        print(j, end = " ")
    print()
# 'end' is a parameter which determines what to print at the end. By default if we write print(), it will give a new line at the end.