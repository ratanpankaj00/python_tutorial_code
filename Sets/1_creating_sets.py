# Set is an unordered collection of unique elements.
s = {10, 20, 20, 30, 40, 50, 50}
# Duplicate elements will be automatically be removed.
print(s)

s1 = {} # This will create a dictionary not a set.
s2 = set() # This is empty set.

# Adding and removing elements in a set.
p ={10,20,30}
s.add(40)
s.update([50, 60, 63])
s.remove(20)
s.discard(100) # No error if not available
x = s.pop() # removes and returns an arbitrary element
