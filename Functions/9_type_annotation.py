from typing import Optional, Union

# Content : TYPE HINT| TYPE ANNOTATION | OPTIONAL | UNION TYPES

# Python is dynamically typed, meaning you don't need to declare variable types explicitly.
#Python provide type hints for this purpose.
def add(a:int, b:int) -> int:
    return a + b

# a:int means a is expected to be an integer.
# ->int means the function is expected to return an integer.

def greet(name:str)->str:
    return "Hello! " + name
print(greet("Ratan"))

#NOTE: Type hint do not enforce types. Python does not automatically reject this call.
print(add("Ratan ", "Pankaj"))

# Type hints with collections
def calculate(nums: list[int]) -> int:
    return sum(nums)
print(calculate([10, 20, 30]))

# Other Examples
names : list[str] = ["A", "B", "C"] #List of strings
marks: dict[str, int] = {"Maths":90, "Physics":93} # Dictionary with string keys and integer values
student: tuple[int, str] = (101, "Ratan") # Tuple containing an integer and string
numbers: set[int] = {1, 2, 3} # Set of integers

# Optional and UNION types: sometimes a function can accept multiple types or return NONE
def display(value: int | str) -> None:
    print(value)

def find_student(roll: int) -> str|None:
    if roll == 101:
        return "Ratan"
    return None