# Traditional method: 
squares = []
for i in range(1, 8):
    squares.append(i*i);

print(squares)

# List Comprehensive approach:
cubes = [i*i*i for i in range(1,5)]
print(cubes)
# To get only even numbers
evens = [i for i in range(1,17) if i%2 == 0]
print(evens)
# To lebel even or odd to the number in range
lst = ["EVEN" if i%2==0 else "ODD" for i in range(1, 6)]
print(lst)

# generate all numbers divisible by 3 from 1 to 30
div_by_3 = [i for i in range(1,30) if i%3==0]
even_squares = [i*i for i in range(1, 10) if i%2 == 0]


# Using iterative and comprehensive approach to capitalise every element in the list.
q_list = ["java", "python", "C++"]
# for i in range (len(q_list)):
#     q_list[i] = q_list[i].upper()
q_list = [i.upper() for i in q_list]
print(q_list)