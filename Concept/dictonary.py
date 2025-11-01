'''
===================================================================
Python Dictionaries: A Comprehensive Revision Guide
===================================================================

Core Properties of Dictionaries
-------------------------------
1. Key-Value Pairs: Dictionaries store data in `key:value` pairs. They are
   highly optimized for retrieving a value when its key is known.

2. Mutable: You can change, add, or remove items after the dictionary is created.

3. No Duplicate Keys: Keys must be unique. If you use the same key more than
   once, the last assignment will overwrite the previous value.

4. Ordered (Python 3.7+): Dictionaries remember the order in which items were
   inserted. In Python versions before 3.7, they were considered unordered.
'''

# ---------------------------------
# 1. Creating a Dictionary
# ---------------------------------
# Dictionaries are defined with curly braces {}.
# Keys must be an immutable type (like string, number, or tuple).
# Values can be any data type, including lists, tuples, or other dictionaries,
# Can be any Python object, whether mutable or immutable
# DICT ={key : value}

info = {
    "name": "Adarsh",                  # Key: "name", Value: "Adarsh"
    "cgpa": "8.57",
    "score": {                         # The value can be another dictionary (nested)
        "chem": 98,
        "math": 99,
        "phy": 95
    },
    "branch": "IT",
    "subject": ["Maths", "Python", "DSA"], # The value can also be a list or tuple.
    12: 12.99                          # A key can be an integer or float.
}

print("--- 1. Initial Dictionary ---")
print(info)


# ---------------------------------
# 2. Accessing Values
# ---------------------------------
# There are two main ways to get the value associated with a key.
# Method A: Square Brackets `[]`
# This is the direct way. It will raise a `KeyError` if the key does not exist.

print("\n--- 2a. Accessing with Square Brackets [] ---")
print('info["score"]:', info["score"])
print('Nested value info["score"]["math"]:', info["score"]["math"])

# The line below would cause a KeyError because the key "age" does not exist.
# print(info["age"])

# Method B: .get() Method
# This is a safer way. It returns `None` if the key is not found, avoiding an error.
# You can also provide a default value to be returned instead of None.

print("\n--- 2b. Accessing with .get() ---")
print('info.get("branch"):', info.get("branch"))
print('info.get("age"):', info.get("age"))  # Key "age" doesn't exist, so it returns None.
print('info.get("age", "Not Available"):', info.get("age", "Not Available")) # Provides a default value.


# ---------------------------------
# 3. Adding and Updating Items
# ---------------------------------
# You can add a new item or update an existing one using assignment.
info["is_adult"] = True  # Adds a new key-value pair
info["cgpa"] = "8.6"     # Updates the value for the existing key "cgpa"

# To add or update multiple items at once, use the .update() method.
# You can pass another dictionary to it.
info.update({"City": "Kolkata", "branch": "Information Technology"})

print("\n--- 3. After Adding and Updating Items ---")
print(info)


# ---------------------------------
# 4. Removing Items
# ---------------------------------
# Use .pop(key) to remove an item by its key. It also returns the removed value.
popped_value = info.pop(12)
print(f"\n--- 4a. After popping key 12 (Popped Value: {popped_value}) ---")
print(info)

# Use .popitem() to remove the last inserted item (LIFO: Last-In, First-Out).
# It returns the removed (key, value) pair as a tuple.
# NOTE: In Python versions before 3.7, it removed an arbitrary item.
last_item = info.popitem()
print(f"\n--- 4b. After .popitem() (Popped Item: {last_item}) ---")
print(info)


# ---------------------------------
# 5. Viewing Keys, Values, and Items
# ---------------------------------
# These methods return "view" objects, which are dynamic and reflect dictionary changes.
print("\n--- 5. Dictionary Views ---")
print("All Keys:", info.keys())
print("All Values:", info.values())
print("All (Key, Value) Pairs:", info.items())

# To get a simple list, you can convert the view objects.
pairs_list = list(info.items())
print("\nItems as a list of tuples:", pairs_list)
print("First pair from the list:", pairs_list[0])


# ---------------------------------
# 6. Iterating Through a Dictionary
# ---------------------------------
# The best practice for looping through a dictionary is to use the .items() method,
# which gives you both the key and the value in each iteration.
print("\n--- 6a. Iterating with .items() (Best Practice) ---")
for key, value in info.items():
    print(f"Key: {key} -> Value: {value}")

print("\n--- 6b. Iterating through a nested dictionary ---")
people = {
    1 : {"name" : "Adarsh",
         "age" : 19,
         "sex" : 'M'
         },
    2 : {"name" : "Deepak",
         "age" : 19,
         "sex" : 'M'
         },
}

print(people.items())

for p_id, p_info in people.items():  # p_id = key and p_info = value
    print("\nPeople ID:", p_id)

    for key in p_info:
        print(f"{key} : {p_info[key]}")

# ---------------------------------
# 7. Dictionary Comprehension
# ---------------------------------
# A concise and powerful way to create new dictionaries.

# Example: Create a dictionary of squares from 0 to 5.
# Here, we also merge it with a pre-existing pair {2: 23}(If needed or else we only have to write the comprehension part).
# The `**` operator unpacks the generated dictionary into the new one.
# Since a key must be unique, the value for key `2` from the comprehension (which is 4)
# will overwrite the initial value of 23.
# The double asterisk (**) is also an unpacking operator, like *, 
# but it works specifically with dictionaries and keyword arguments

squares = {2: 23, **{x: x * x for x in range(6)}}
print("\n--- 7. Dictionary from Comprehension ---")
print(squares)


# ---------------------------------
# 8. Checking for Keys with 'in'
# ---------------------------------
# The `in` operator is a fast way to check if a KEY exists in a dictionary.
# IMPORTANT: This membership test is only for keys, not values.
print("\n--- 8. Checking for Keys with 'in' ---")
print("Is key `4` in squares?", 4 in squares)          # True, because 4 is a key.
print("Is key `16` in squares?", 16 in squares)        # False, 16 is a value, not a key.
print("Is key `49` in squares?", 49 in squares)        # False, 49 is not a key.
print()

# ---------------------------------
# 9. Merging two dictionaries
# ---------------------------------
# This creates a new dictionary that combines all key value pairs from both dictionaries.
# If there are duplicate keys, the value from the second dictionary will overwrite the first.

dict1 = {
    "name" : "lalu",
    "age" : 12,
}

dict2 = {
    "gender" : "male",
    "D.O.B" : "15th August 2000",
}

dict3 = {**dict1, **dict2}

print(dict3.items())

# ---------------------------------------
# 10. NESTING CONDITION
# ------------------------------------
"""
Topic: Nesting Lists and Dictionaries in Python
Description:
    This code demonstrates different ways to nest lists and dictionaries.
    Nesting means placing one data structure inside another.
    Common use cases: Storing complex data (like JSON), student records, etc.
"""

# 1️⃣ Nesting List inside a List (2D List or Matrix)
matrix = [
    [1, 2, 3],  # First row
    [4, 5, 6],  # Second row
    [7, 8, 9]   # Third row
]
# Accessing elements
print(matrix[0])       # First row → [1, 2, 3]
print(matrix[1][2])    # Second row, 3rd element → 6


# 2️⃣ Nesting Dictionary inside a List (List of Dictionaries)
students = [
    {"name": "Ritik", "age": 21},
    {"name": "Aman", "age": 20},
    {"name": "Priya", "age": 22}
]
# Accessing data
print(students[0]["name"])  # Output: Ritik


# 3️⃣ Nesting List inside a Dictionary
marks = {
    "Ritik": [90, 85, 88],   # Ritik's marks
    "Aman": [80, 79, 92]     # Aman's marks
}
# Accessing marks
print(marks["Ritik"][1])  # Output: 85


# 4️⃣ Nesting Dictionary inside a Dictionary
student_data = {
    "Ritik": {"age": 21, "marks": 90},
    "Aman": {"age": 20, "marks": 85}
}
# Accessing nested dictionary value
print(student_data["Ritik"]["marks"])  # Output: 90


# 5️⃣ Combining All (Complex Example)
school = {
    "class10": [
        {"name": "Ritik", "marks": [90, 85, 88]},
        {"name": "Aman", "marks": [80, 79, 92]}
    ]
}
# Accessing deeply nested data
print(school["class10"][0]["marks"][2])  # Output: 88

# ----------------------------------------------------------------REAVISION
#   
# ----------------------------------------------------------------
"""
Topic: Dictionary Operations in Python
Description:
    A dictionary is an unordered collection of key-value pairs.
    Common operations include: create, access, update, delete, and built-in methods.
"""

# 1️⃣ Creating a dictionary
student = {"name": "Ritik", "age": 21, "marks": 90}

# 2️⃣ Accessing elements using key
print(student["name"])      # Output: Ritik
print(student.get("age"))   # Output: 21 (safe way, returns None if key not found)

# 3️⃣ Adding new key-value pair
student["city"] = "Delhi"   # Adds 'city' key
print(student)

# 4️⃣ Updating existing value
student["marks"] = 95       # Updates marks
print(student)

# 5️⃣ Removing elements
student.pop("city")         # Removes 'city'
print(student)

student.popitem()           # Removes last inserted item (age or marks)
print(student)

del student["name"]         # Deletes 'name' key
print(student)

student.clear()             # Removes all items → empty dict
print(student)

# 6️⃣ Dictionary length
student = {"name": "Ritik", "age": 21}
print(len(student))         # Output: 2

# 7️⃣ Check if a key exists
print("name" in student)    # True
print("marks" in student)   # False

# 8️⃣ Looping through dictionary
for key in student:
    print(key, student[key])  # Prints keys and values

for value in student.values():
    print(value)  # Prints only values

for key, value in student.items():
    print(key, value)  # Prints key-value pairs

# 9️⃣ Copying a dictionary
copy_dict = student.copy()
print(copy_dict)

# 🔟 Merging two dictionaries (Python 3.9+)
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = dict1 | dict2  # Union operator
print(merged)

# 1️⃣1️⃣ Dictionary Comprehension (short form to create dict)
squares = {x: x*x for x in range(1, 6)}
print(squares)  # {1:1, 2:4, 3:9, 4:16, 5:25}
