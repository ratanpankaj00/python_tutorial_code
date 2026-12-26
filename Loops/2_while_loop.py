# while loop executes as long as its condition remains true.
i = 1
while i <= 5:
    print(i, end = " ")
    i += 1
print()
for i in range(1, 5):
    for j in range(1,3):
        print(i,j)


# Print pattern
for i in range(1,6):
    for j in range(0,i):
        print("*", end = "")
    print()