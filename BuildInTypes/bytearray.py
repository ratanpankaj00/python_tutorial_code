# NOTE : similiar to byte but mutable.

b = bytearray([45, 43, 32])
b[0] = 90
print(b) #bytearray(b'Z+ ')
print(type(b))
print(b[2])