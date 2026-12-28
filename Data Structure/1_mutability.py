# Mutable : An object whose contents can be changed after creation. Ex : list, dict, set, bytearray

# Immutable : An object whose contents cannot be changed after creation. Ex : int, float, bool, str, tuple, frozenset, byte

import copy
# Shallow copy
a = [[1, 2], [3, 4]]
b = copy.copy(a)
b[0][0] = 100
print(a)
print(b)

# Deep copy
c = [1, 4, 2, 6, 3]
d = copy.deepcopy(c)
c[0] = 100
print(c)
print(d)
