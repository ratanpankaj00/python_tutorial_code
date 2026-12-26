a = 5
b = 3

print(a&b)
print(a|b)
print(a^b)
print(~b)
print(a<<1)
print(a>>1)

'''
IMP : Precedence of operations in python.
1 --> ()
2 --> **
3 --> +x, -x, ~x
4 --> *, /, //, %
5 --> +, -
6 --> <<, >>
7 --> &
8 --> ^
9 --> |
10 --> comparisons, in, is
11 --> not
12 --> and
13 --> or

1. Multiplication and division happens before addition or subtraction.
2. Parenthesis can change the order.
3. Exponential is right-associative, so 2 ** 3 ** 2 means 2 ** (3 ** 2) and returns 512.
'''