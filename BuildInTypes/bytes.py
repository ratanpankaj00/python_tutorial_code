''' NOTE: 1. Stores an immutable sequence of byte.
2. Each element is an integer from 0 to 255
3. Used in binary data, images, files and network communication.
'''

b = bytes([65, 66, 54])
print(b) # AB6
print(type(b)) # <class 'bytes'>
print(b[2]) # 54
