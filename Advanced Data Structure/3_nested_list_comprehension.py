# List Comprehension | Dictionary Comprehension

# 1. List Comprehension
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
result1 = [x for row in matrix for x in row]
result2 = []
for row in matrix:
    for x in row:
        result2.append(x)
print(result2)
# result1 and result2 are equivalent to each other for filling the list.

# MULTIPLE CONDITITON
nums = range(1, 21)
result3 = [x for x in nums if x % 2 == 0 and x % 3 == 0]
print(result3)

# Conditional expression inside comprehension
nums = [1, 2, 3, 4, 5]
result4 = ["EVEN" if x % 2 == 0 else "ODD" for x in nums]
print(result4)

# 2. Dictionary Comprehension
nums = range(1, 11)
squares = {x: x*x for x in nums if x % 2 == 0}
print(squares)

# 3. Set Comprehension
words = ["apple", "banana", "apple", "mango"]
lengths = {len(word) for word in words}
print(lengths) # Duplicates are automatically removed.

