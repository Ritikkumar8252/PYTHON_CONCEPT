"""
📘 PYTHON LOOPS - COMPLETE REVISION NOTES

Loops are used to execute a block of code multiple times.

🔸 Types of Loops in Python:
1. for loop
2. while loop
3. Nested loops
4. Loop control statements: break, continue, pass
"""

# -------------------------------------------------------
"""
🔹 FOR LOOP
Used to iterate over a sequence (like list, string, range, etc.)
"""

# Example: Looping through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Example: Looping using range() function conjuction with other function
for i in range(5):  # prints 0 to 4
    print(i)

# Example: Range with step
for i in range(2, 11, 2):  # prints even numbers from 2 to 10
    print(i)

# -------------------------------------------------------
"""
🔹 WHILE LOOP
Repeats a block of code as long as a condition is True.
"""

count = 0
while count < 5:
    print("Count:", count)
    count += 1  # important to prevent infinite loop

# -------------------------------------------------------
"""
🔹 NESTED LOOPS
Loop inside another loop.
"""

for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")

# -------------------------------------------------------
"""
🔹 LOOP CONTROL STATEMENTS

1. break → Exit the loop immediately.
2. continue → Skip current iteration, go to next.
3. pass → Placeholder, does nothing.

Examples:
"""

# break example
for i in range(5):
    if i == 3:
        break
    print("Break loop value:", i)  # 0 1 2

# continue example
for i in range(5):
    if i == 3:
        continue
    print("Continue loop value:", i)  # skips 3

# pass example (often used in function or loop stubs)
for i in range(3):
    pass  # no operation

# -------------------------------------------------------
"""
🔹 LOOP WITH ELSE

The else block executes if the loop finishes without a break.
"""

for num in range(3):
    print("Checking", num)
else:
    print("Loop finished normally without break.")

# -------------------------------------------------------
"""
🧠 SUMMARY:

✅ Use `for` when you know the number of iterations.
✅ Use `while` when the number of iterations is unknown (condition-based).
✅ Use `break` to exit early, `continue` to skip, and `pass` as a placeholder.
✅ Loop with `else` helps track if the loop ended normally.

🔁 Loops are essential for repetition, automation, and data processing.
"""


# =====>>>>> finding heighest  score

#Method ( using function)
scores = [89, 76, 95, 67, 88, 92]
highest_score = max(scores)
print("The highest score is:", highest_score)

#Method2 (Using  loops)
scores = [45, 67, 88, 92, 54]
highest = scores[0]
for score in scores:
    if score > highest:
        highest = score
print("Highest score is:", highest)

# ======>>>>>>>>> FIZZZBUZZ Problemm......

for num in range(1, 101):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)

