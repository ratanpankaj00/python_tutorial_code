# Creating a nested dictionaries.
students = {
    "Ratan Pankaj" : {"Roll Nos": "126AI0013", "marks":23},
    "Saurav Kumar" : {"Roll Nos": "126CS0011", "marks":98},
    "Preek Dubey" : {"Roll Nos": "126EC0022", "marks":77}
}

#Accessing elements: 
print(students["Ratan Pankaj"]) # {'Roll Nos': '126AI0013', 'marks': 23}
print(students["Ratan Pankaj"]["Roll Nos"]) # 126AI0013

# Comprehensive creation:
squares = [i*i for i in range(1, 6)] # This is a list
square = {i : i*i for i in range(1,6)} # This is a dictionary
print(squares)
print(square)