# Creation of list : Lists are mutable, resized dynamically supports slicing and indexing
numbers = [4, 89, 34, 0, 17]
names = ["Harry", "Ratan", "Pankaj", "Pramod"]
mixed = [45, True, "Raghav", [4, 'a']]

# Lists use 0 based indexing just like java/C++ arrays
lst = [32, 45, 65, 9, 7, 0, 81]
#List Indexing
print(lst[4])
print(lst[6])
#List Slicing
print(lst[::])
print(lst[2:6])
print(lst[2:6:2])

#Lists are mutable
arr = [1,2,3,4,5]
arr[0] = 100
arr.append(200) # To add an element at the end of the list.
print(arr)
arr.extend([32, 300, 89, 300, 300]) # To add multiple element at the end of the list.
arr.insert(0,101)
print(arr) # [101, 100, 2, 3, 4, 5, 200, 32, 300, 89]
arr.remove(3) # Removes the first matching value.
print(arr.pop(3)) # Removes as well as returns the element at the given index.
arr.index(200) # returns the first index of matching value.
print(arr.count(300))

crr = sorted(arr) # Returns a new sorted array.
arr.sort() #Sort list in place 
print(crr)
arr.reverse() #reverse list in place
brr = arr.copy() # Creates a shallow copy of given list
print(arr)
