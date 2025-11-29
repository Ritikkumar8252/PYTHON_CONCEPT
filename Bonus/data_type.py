'''
🔢 Basic Built-in Data Types
Data Type	Example	      Description

int	        x = 10	        Integer numbers     (positive, negative, zero)
float	    x = 3.14	    Decimal or floating-point numbers
complex	    x = 2 + 3j	    Complex numbers with real and imaginary parts
bool	    x = True	    Boolean values: True or False
str	        x = "hello"	    String (text) data

'''

#  -------> Type Error, Type Checking and Type Conversion

"""
📘 Type Error, Type Checking, and Type Conversion in Python

This section covers:
1. TypeError: Common type mismatch issues.
2. Type Checking: How to check variable data types.
3. Type Conversion: Changing one data type to another (casting).

Useful for debugging, input validation, and avoiding runtime errors.
"""

# 🔹 TYPE ERROR EXAMPLE
# TypeError occurs when incompatible types are used in an operation
a = 5
b = "hello"

# Uncommenting the line below will raise a TypeError:
# print(a + b)  # ❌ Can't add int and str

# 🔹 TYPE CHECKING
# You can check variable types using type() or isinstance()

x = 10
print("Type of x:", type(x))  # ➜ <class 'int'>

# isinstance() checks if a variable is of a certain type
print(isinstance(x, int))   # ➜ True
print(isinstance(x, str))   # ➜ False

# 🔹 TYPE CONVERSION (CASTING)
# Converting one type to another using built-in functions

# Explicit Conversion (Manual)
str_num = "100"           # String
int_num = int(str_num)    # ➜ Converts str to int
print(int_num + 1)        # ➜ 101

# Implicit Conversion (Automatic)
a = 5         # int
b = 2.0       # float
c = a + b     # ➜ int is automatically converted to float
print("Result of a + b:", c)  # ➜ 7.0

# Other Useful Conversions:
print(int(3.9))           # ➜ 3
print(float("2.5"))       # ➜ 2.5
print(str(123))           # ➜ "123"
print(list("abc"))        # ➜ ['a', 'b', 'c']
print(tuple([1, 2, 3]))   # ➜ (1, 2, 3)
print(set([1, 1, 2]))     # ➜ {1, 2}

# ✅ Use cases:
# - Preventing errors in user input (e.g., str to int)
# - Dynamically checking types before performing operations
# - Avoiding unwanted crashes due to mismatched types

#       > EG:- add in one line of your name  and age
name = "ritik"
age = 19 
print(f"my Name is {name} and my  Age is{age}")

#---------------->>>>>>>           <<<<<<<<<<<-------------------------

"""
📘 MATHEMATICAL OPERATIONS IN PYTHON

This section covers:
1. Basic arithmetic operators: +, -, *, /, %, //, **
2. Operator precedence
3. Useful math functions from the math module

Useful for handling numeric operations in data processing, algorithms, and logic building.
"""

# ✅ BASIC ARITHMETIC OPERATORS

a = 10
b = 3

# ➕ Addition
print(a + b)   # ➜ 13

# ➖ Subtraction
print(a - b)   # ➜ 7

# ✖️ Multiplication
print(a * b)   # ➜ 30

# ➗ Division (float result)
print(a / b)   # ➜ 3.333...

# 🟰 Floor Division (removes decimal part)
print(a // b)  # ➜ 3

# 🧮 Modulo (gives remainder)
print(a % b)   # ➜ 1

# 🔼 Exponentiation (power)
print(a ** b)  # ➜ 1000 (10^3)


"""
📘 OPERATOR PRECEDENCE IN PYTHON

Operator precedence determines the order in which operations are evaluated in an expression.
Python follows the BODMAS rule (Brackets, Orders, Division, Multiplication, Addition, Subtraction),
but includes many more operators.

This section includes:
1. Precedence order from highest to lowest
2. Example expressions
3. How to use parentheses to override default precedence
"""

# ✅ PRECEDENCE TABLE (HIGHEST TO LOWEST)

# 1. ()            ➜ Parentheses
# 2. **            ➜ Exponentiation
# 3. +x, -x, ~x     ➜ Unary plus, minus, bitwise NOT
# 4. *, /, //, %   ➜ Multiplication, Division, Floor Div, Modulo
# 5. +, -          ➜ Addition, Subtraction
# 6. <<, >>        ➜ Bitwise shift
# 7. &             ➜ Bitwise AND
# 8. ^             ➜ Bitwise XOR
# 9. |             ➜ Bitwise OR
# 10. ==, !=, >, <, >=, <= ➜ Comparisons
# 11. not          ➜ Logical NOT
# 12. and          ➜ Logical AND
# 13. or           ➜ Logical OR
# 14. =, +=, etc.  ➜ Assignment

# ✅ EXAMPLES

print(10 + 5 * 2)       # ➜ 20 → * has higher precedence than +
print((10 + 5) * 2)     # ➜ 30 → Parentheses override precedence
print(2 ** 3 ** 2)      # ➜ 512 → Right-to-left: 3**2 = 9 → 2**9 = 512

# Logical operations
print(True or False and False)  # ➜ True → and runs before or

# Mixed example with comparison
print(3 + 4 > 5)        # ➜ True → 3+4 = 7 > 5

# Bitwise operations
print(4 + 3 << 1)       # ➜ 14 → 4+3 = 7 → 7 << 1 = 14
#The << operator shifts the bits of the number to the left by the number of positions specified.

#7 in binary is: 00000111
# Shifting left by 1 means we add one zero to the right:
# 00000111 << 1 → 00001110
# 00001110 in binary is 14 in decimal.

# ✅ BEST PRACTICE:
# Always use parentheses () to group expressions and avoid confusion,
# especially when mixing different types of operators.

result = 10 + 5 * 2        # ➜ 10 + (5×2) = 20
print("Precedence result:", result)

# To change precedence, use brackets
result2 = (10 + 5) * 2     # ➜ (15) × 2 = 30
print("With brackets:", result2)

# ✅ USING math MODULE FOR ADVANCED MATH
import math

# Square root
print(math.sqrt(16))       # ➜ 4.0

# Power (alternative to **)
print(math.pow(2, 3))      # ➜ 8.0

# Trigonometric functions (input in radians)
print(math.sin(math.pi / 2))  # ➜ 1.0

# Logarithmic function
print(math.log10(100))     # ➜ 2.0

# Constants
print(math.pi)             # ➜ 3.141592...
print(math.e)              # ➜ 2.718281...

# ✅ Use cases:
# - Arithmetic in real-world problems
# - Game logic or physics engines
# - Financial and scientific calculations

"""
📘 NUMBER MANIPULATION & F-STRINGS IN PYTHON

This section covers:
1. Basic number manipulation: rounding, formatting, absolute values, etc.
2. f-Strings: modern and powerful way to embed variables in strings.

Useful for reporting, printing results cleanly, formatting outputs in finance, UI, logging, etc.
"""

# ✅ BASIC NUMBER MANIPULATION

x = -7.345

# 🔸 Absolute value
print(abs(x))             # ➜ 7.345

# 🔸 Rounding to nearest integer
print(round(x))           # ➜ -7

# 🔸 Rounding to 2 decimal places
print(round(x, 2))        # ➜ -7.35

# 🔸 Power (alternative to **)
print(pow(2, 3))          # ➜ 8

# 🔸 Min and Max
print(min(3, 5, 2))       # ➜ 2
print(max(3, 5, 2))       # ➜ 5

# 🔸 Converting float to int (truncates decimals)
print(int(5.99))          # ➜ 5

# 🔸 Formatting decimal to fixed digits using format()
pi = 3.141592653
print(format(pi, ".2f"))  # ➜ "3.14"

# ✅ F-STRINGS (Formatted String Literals)
# Introduced in Python 3.6 → easiest way to embed expressions inside strings

name = "Ritik"
age = 20

# 🔸 Basic f-string with variables
print(f"My name is {name} and I am {age} years old.")

# 🔸 Embed expressions inside f-string
print(f"In 5 years, {name} will be {age + 5} years old.")

# 🔸 Format numbers inside f-strings
price = 49.999
print(f"The final price is ₹{price:.2f}")  # ➜ ₹50.00

# 🔸 Aligning text using f-strings
print(f"|{'Left':<10}|{'Center':^10}|{'Right':>10}|")

"""
📘 FORMATTING TABLES WITH F-STRINGS IN PYTHON

This section demonstrates:
1. How to align strings and numbers using f-strings.
2. How to create a simple text-based table with headers and rows.

Useful for creating clean console outputs, reports, or logs when working with structured data.
"""

# ✅ TABLE HEADER
# '<10' ➜ left-align within 10 characters
# '^10'  ➜ center-align within 5 characters
# '>10' ➜ right-align within 10 characters
print(f"|{'Name':<10}|{'Age':^10}|{'City':>10}|")

# ✅ SEPARATOR LINE FOR VISUAL CLARITY
print(f"|{'-'*10}|{'-'*10}|{'-'*10}|")

# ✅ TABLE ROWS WITH DATA
print(f"|{'Ritik':<10}|{20:^10}|{'Delhi':>10}|")
print(f"|{'Aman':<10}|{22:^10}|{'Mumbai':>10}|")
print(f"|{'Neha':<10}|{19:^10}|{'Bangalore':>10}|")

# Output:-
#           |Name      | Age |      City|
#           |----------|-----|----------|
#           |Ritik     |  20 |     Delhi|
#           |Aman      |  22 |    Mumbai|
#           |Neha      |  19 | Bangalore|

# ✅ Use cases:
# - Print clean and readable logs or reports
# - Format numbers for invoices, currency, statistics
# - Dynamically construct strings with logic inside




#  ------->>>>>>     EXAMPLE     <<<<<<<------------


print(2--4)     # ➜ 2 - (-4) = 6
print(2---4)    # ➜ 2 - (-(-4)) = 2 - 4 = -2
print(2----4)   # ➜ 2 - (-(-(-4))) = 2 - (-4) = 6
print(2+--4)    # ➜ 2 + (-(-4)) = 2 + 4 = 6
print(---4)     # ➜ -(-(-4)) = -4
print(--4)      # ➜ -(-4) = 4

#  THIS TYPE SAME FOR '++++'
"""
📌 MULTIPLE UNARY OPERATORS EXAMPLE

✅ Expression like 2++++++++++++4 is valid.
    - Multiple unary `+` have **no effect**.
    - So, 2 + + + + + + 4 ➝ 2 + 4 ➝ 6

⚠️ Avoid in real code for better readability.
"""
