s = "pythOn  pRogramming  "
print(s.upper()) # All letter to uppercase
print(s.lower()) # All letter to loewercase
print(s.capitalize()) # only capitalise the first letter
print(s.title()) # Capitalise all the words
print(s.strip()) # Trims the starting and ending zeros
print(s.replace('m', 'n')) # Replaces m with n in the whole string
print(s.split(" ")) # Splits the string in many parts when ever it sees the entered value
print(s.find("m")) # return the first string index of input 
print(s.find("m", 16)) # return the first string of starts searching from 16th index
print(s.count("m")) # counts the total number of occurances of m in the string
print(s.startswith("py")) # return true only if the string starts with given string
print(s.endswith("ing  ")) # returns true only if the string ends with given string

#Converting a Long String into list of strings
print("Java Python C".split())
print("Java,Python,C".split(","))

# join them into Long String
languages = ["Java", "C++", "C", "Python"]
print(" ".join(languages))
print("-".join(languages))