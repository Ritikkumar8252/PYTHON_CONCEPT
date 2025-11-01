"""
📘 CONTROL FLOW & LOGICAL OPERATORS IN PYTHON

This section covers:
1. Control flow statements: if, elif, else
2. Logical operators: and, or, not
3. Combined usage in conditions

Useful for making decisions and handling multiple conditions in programs.
"""

# ✅ CONTROL FLOW STATEMENTS

# 🔸 if statement – checks a condition and executes if it's True
x = 10
if x > 5:
    print("x is greater than 5")

# 🔸 if-else – choose between two blocks
if x % 2 == 0:
    print("x is even")
else:
    print("x is odd")

# 🔸 if-elif-else – chain multiple conditions
marks = 85
if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: D")

# ✅ LOGICAL OPERATORS
"""
📘 LOGICAL OPERATORS IN PYTHON

Logical operators are used to combine multiple boolean expressions (True/False conditions).
Python supports three logical operators: and, or, not.

This section demonstrates:
1. How each logical operator works
2. Truth table examples
3. Common use cases in conditions
"""

# ✅ LOGICAL OPERATOR: AND
# Returns True if BOTH conditions are True
# Truth Table:
# True and True   → True
# True and False  → False
# False and True  → False
# False and False → False

age = 20
has_id = True
if age >= 18 and has_id:
    print("✔ Access granted (AND)")  # Output: ✔ Access granted

# ✅ LOGICAL OPERATOR: OR
# Returns True if AT LEAST ONE condition is True
# Truth Table:
# True or True    → True
# True or False   → True
# False or True   → True
# False or False  → False

is_student = False
has_discount_code = True
if is_student or has_discount_code:
    print("✔ You get a discount (OR)")  # Output: ✔ You get a discount

# ✅ LOGICAL OPERATOR: NOT
# Reverses the Boolean value
# not True  → False
# not False → True

is_logged_in = False
if not is_logged_in:
    print("✘ Please log in (NOT)")  # Output: ✘ Please log in

# ✅ COMBINED USAGE EXAMPLE

username = "ritik"
password = "admin123"
if username == "ritik" and password == "admin123":
    print("🔐 Login successful")
else:
    print("❌ Invalid credentials")

# some more on this......

a = 7
b = 12

# 🔸 and – all conditions must be True
if a > 5 and b > 10:
    print("Both conditions are True")

# 🔸 or – at least one condition must be True
if a < 5 or b > 10:
    print("At least one condition is True")

# 🔸 not – reverses a condition
is_active = False
if not is_active:
    print("The status is inactive")

# ✅ COMBINING CONTROL FLOW & LOGICAL OPERATORS

age = 20
has_id = True

if age >= 18 and has_id:
    print("Access granted")
else:
    print("Access denied")

# ✅ USE CASES:
# - Decision making in real-life applications
# - Form validations, access control, multi-branch logic
# - Cleanly managing multiple conditions in programs

"""
Structure:
if condition1:
    if condition2:
        # Do something
    else:
        # Do something else
else:
    # Outer else block
"""

# ✅ EXAMPLE 1: Checking age and nationality
age = 20
citizen = "India"

if age >= 18:
    if citizen == "India":
        print("✔ You are eligible to vote in India.")
    else:
        print("❌ You must be an Indian citizen to vote.")
else:
    print("❌ You must be 18 or older to vote.")


# NOTE :---> IF IS USED IN PLACE OF else AND elif  then IF condition check every time

#   <<<<<<<<<<<<<------------------>>>>>>>>>>>>>

"""
📘 PYTHON PIZZA DELIVERY BILLING PROGRAM

This program calculates the total bill based on:
1. Pizza size: Small (S), Medium (M), or Large (L)
2. Add-ons: Pepperoni (₹2-₹3) and Extra Cheese (₹1)

Pricing Rules:
- Small Pizza (S) = ₹15
- Medium Pizza (M) = ₹20
- Large Pizza (L) = ₹25
- Add Pepperoni:
    - Small: ₹2
    - Medium/Large: ₹3
- Extra Cheese for any size: ₹1

Use Case:
- Teaches control flow, nested if-else, input handling, and logical branching.
"""

# 👋 Greet the user
print("Welcome to Python Pizza Deliveries!")

# 📝 Take input from user and convert to uppercase for consistent comparison
size = input("What size of pizza do you want? S, M, or L: ").upper()
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ").upper()
extra_cheese = input("Do you want extra cheese? Y or N: ").upper()

# 💰 Initialize bill amount to zero
bill = 0

# 🔹 Step 1: Determine base price based on pizza size
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("❌ Invalid size selected. Please enter S, M, or L.")

# 🔹 Step 2: Add pepperoni cost
if pepperoni == "Y":
    if size == "S":
        bill += 2
    elif size in ["M", "L"]:  # Applies to both medium and large
        bill += 3

# 🔹 Step 3: Add extra cheese cost
if extra_cheese == "Y":
    bill += 1

# ✅ Final output
print(f"🧾 Final bill: ₹{bill}")


