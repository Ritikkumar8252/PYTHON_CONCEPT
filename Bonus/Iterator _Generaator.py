"""
============================================
PYTHON ITERATORS & GENERATORS - QUICK REVISION
============================================

ITERATORS
---------
Definition:
    - Objects that allow traversal through elements one by one.
    - Implement the iterator protocol: __iter__() and __next__().
    - StopIteration is raised when no elements remain.

Key Points:
    - Iterable: Object that can return an iterator (list, tuple, string, etc.).
    - Iterator: Object returned by iter(), which gives elements via next().
    - Use `iter()` to get an iterator, and `next()` to fetch elements.
"""
# Example:
my_list = [1, 2, 3]
my_iter = iter(my_list)
print(next(my_iter))  # 1
print(next(my_iter))  # 2

# Custom Iterator:

class CountUpTo:
    """
    A custom iterator that counts numbers starting from 1 up to a given limit.

    Attributes:
    -----------
    limit : int
        The maximum number up to which the iterator will count.
    current : int
        The current number in the counting sequence (starts at 1).

    Methods:
    --------
    __iter__():
        Returns the iterator object itself (required for iteration).
    __next__():
        Returns the next number in the sequence until the limit is reached.
        Raises StopIteration when the count exceeds the limit.
    """

    def __init__(self, limit):
        """
        Initialize the iterator with a given limit.

        Parameters:
        -----------
        limit : int
            The number up to which the iterator should count.
        """
        self.limit = limit   # Store the maximum limit for counting
        self.current = 1     # Start counting from 1

    def __iter__(self):
        """
        Return the iterator object itself.

        This is required so that the object can be used in
        a for-loop or with functions like iter().
        """
        return self

    def __next__(self):
        """
        Return the next number in the sequence.

        If the current number is less than or equal to the limit,
        return it and increment the counter.
        Otherwise, raise StopIteration to signal the end of iteration.
        """
        if self.current <= self.limit:
            val = self.current     # Store current value to return
            self.current += 1      # Move to the next number
            return val
        else:
            # StopIteration is a built-in exception that tells Python
            # the iteration is complete (used internally by for-loops).
            raise StopIteration
# Example usage:
counter = CountUpTo(5)
for num in counter:
    print(num)


# output:
#       1
#       2
#       3
#       4
#       5

"""
Benefits of Iterators:
    1. Memory efficiency (lazy evaluation)
    2. Can handle infinite sequences
    3. No need to store all data in memory
    4. Work with data streams

--------------------------------------------
GENERATORS
--------------------------------------------
Definition:
    - Special functions using `yield` instead of `return`.
    - Automatically create an iterator object.
    - Produce values lazily, pausing between yields.

Difference: return vs yield
    - return: Outputs one final value and ends function.
    - yield: Outputs a value, pauses function, resumes on next().

How Generators Work:
    1. Calling a generator function returns a generator object.
    2. Code runs until first `yield` when next() is called.
    3. Execution resumes from the last yield point.
    4. StopIteration is raised when finished.
"""
# Example:

def count_to_three():
    yield 1
    yield 2
    yield 3
g = count_to_three()
print(next(g))  # 1

# Generator Expressions:
#     - Similar to list comprehension but uses ().
#     - Memory efficient: values generated on demand.
#     Example:
squares = (x**2 for x in range(5))

"""
When to Use Generators:
    - Large datasets
    - File reading (line-by-line)
    - Infinite sequences
    - Data processing pipelines

When to Avoid:
    - Need random access
    - Multiple iterations over same data
"""
# Memory Comparison:
big_list = [i for i in range(1000000)]   # ~8MB
big_gen  = (i for i in range(1000000))   # ~200 bytes

"""
Advanced Generator Methods:
    send(value): Sends a value into the generator.
    throw(exception): Raises an exception inside generator.
    close(): Stops the generator.
"""
# Example send():
def greeter():
    name = yield "What's your name?"
    yield f"Hello, {name}!"
g = greeter()
print(next(g))         # What's your name?
print(g.send("Ritik")) # Hello, Ritik!
"""
--------------------------------------------
GENERATOR PIPELINES
--------------------------------------------
Example:
"""
def numbers():
    for i in range(1, 6):
        yield i
def squares(seq):
    for n in seq:
        yield n*n
def even_only(seq):
    for n in seq:
        if n % 2 == 0:
            yield n
pipeline = even_only(squares(numbers()))
print(list(pipeline))  # [4, 16]


# PIPELINE OF GENERATORS EXPLANATION
# -----------------------------------

# We have three generator functions:
# 1. numbers()  → yields numbers from 1 to 5
# 2. squares(seq)  → takes an iterable 'seq', yields the square of each element
# 3. even_only(seq) → takes an iterable 'seq', yields only even numbers

# Execution Flow:
# ---------------
# 1. numbers():
#    - A generator function with 'yield'
#    - Generates: 1, 2, 3, 4, 5 (one at a time)

# 2. squares(numbers()):
#    - Takes each number from numbers()
#    - Yields its square:
#        1 → 1
#        2 → 4
#        3 → 9
#        4 → 16
#        5 → 25

# 3. even_only(squares(numbers())):
#    - Takes each squared number
#    - Checks if it's even (n % 2 == 0)
#    - Yields only those that are even:
#        From [1, 4, 9, 16, 25] → keeps [4, 16]

# Final Output:
# -------------
# pipeline = even_only(squares(numbers()))
# list(pipeline) → [4, 16]

# Key Concept:
# ------------
# - This is a **generator pipeline**: the output of one generator flows into the next.
# - Values are processed one-by-one (lazy evaluation) instead of creating intermediate lists.


"""
--------------------------------------------
KEY POINTS
--------------------------------------------
1. yield pauses function & keeps state.
2. Generators are one-time use.
3. Iterators & generators both follow the iterator protocol.
4. Perfect for large datasets and streaming data.
5. StopIteration ends iteration.
6. Generator expressions = concise syntax.
============================================
""""""
1. CREATING AN ITERATOR FROM AN ITERABLE
----------------------------------------
- Any iterable (list, tuple, string, etc.) can produce an iterator using iter().
- The iterator remembers its position and can be advanced using next() or __next__().
- When the sequence ends, StopIteration is raised.
"""

our_list = [44, 77, 11, 33]
our_iter = iter(our_list)  # Create iterator from list

print(next(our_iter))  # → 44 (first element)
print(next(our_iter))  # → 77 (second element)
print(our_iter.__next__())  # → 11 (same as next())
print(next(our_iter))  # → 33 (last element)
# print(next(our_iter))  # Would raise StopIteration if uncommented

"""
2. CUSTOM ITERATOR CLASS
----------------------------------------
- We define a class with:
    __iter__(): Returns the iterator object itself.
    __next__(): Produces the next value or raises StopIteration.
- Example: Powers of 2 up to a given max exponent.
"""

class pow_of_two:
    """Iterator that generates powers of 2 up to the given max exponent."""
    def __init__(self, max=0):
        self.max = max
    def __iter__(self):
        self.n = 0
        return self
    def __next__(self):
        if self.n <= self.max:
            result = 2 ** self.n
            self.n += 1
            return result
        else:
            raise StopIteration

print(pow_of_two.__doc__)  # Prints docstring of the class
a = pow_of_two(4)          # max exponent = 4
i = iter(a)
print(next(i))  # 2^0 = 1
print(next(i))  # 2^1 = 2
print(next(i))  # 2^2 = 4
print(next(i))  # 2^3 = 8
print(next(i))  # 2^4 = 16

"""
3. INFINITE ITERATOR
----------------------------------------
- Iterators can also be infinite by never raising StopIteration.
- Example: Even numbers starting from 0.
"""

class infinite_iterator:
    """Infinite iterator yielding even numbers starting from 0."""
    def __iter__(self):
        self.num = -2
        return self
    def __next__(self):
        self.num += 2
        return self.num

print(infinite_iterator.__doc__)
a2 = infinite_iterator()
i2 = iter(a2)
print(next(i2))  # 0
print(next(i2))  # 2
print(next(i2))  # 4
print(next(i2))  # 6

"""
4. BASIC GENERATOR FUNCTION
----------------------------------------
- Generator functions use 'yield' instead of 'return'.
- Each 'yield' pauses the function, saving its state, and resumes from there on next().
- Example: A generator that yields 1, 2, 3 with print statements showing when execution resumes.
"""

def my_generator():
    """Example generator yielding 3 numbers, with print statements to show execution order."""
    n = 1
    print("First yield")
    yield n
    n += 1
    print("Second yield")
    yield n
    n += 1
    print("Third yield")
    yield n

a = my_generator()
print(next(a))  # Runs until first yield → prints "First yield" then yields 1
print(next(a))  # Resumes after first yield → prints "Second yield" then yields 2
print(next(a))  # Resumes after second yield → prints "Third yield" then yields 3

# Looping over a generator restarts it from the beginning
for item in my_generator():
    print(item)

"""
5. GENERATOR WITH LOOP
----------------------------------------
- Generators can be used with loops to yield multiple values without storing them all at once.
- Example: Reverse a string by yielding characters from the end to start.
"""

def reverse_string(my_string):
    """Generator that yields characters of a string in reverse order."""
    for i in range(len(my_string) - 1, -1, -1):
        yield my_string[i]

for char in reverse_string("REDRUM"):
    print(char)

"""
6. GENERATOR EXPRESSION
----------------------------------------
- Short syntax to create a generator: (expression for item in iterable).
- Works like list comprehensions but produces values lazily (one at a time).
"""

squares = (x**2 for x in range(5))  # Generates 0, 1, 4, 9, 16 lazily
print(next(squares))  # 0
print(next(squares))  # 1
print(next(squares))  # 4
print(next(squares))  # 9
print(next(squares))  # 16

"""
7. SUMMATION USING GENERATOR EXPRESSION
----------------------------------------
- sum() can take a generator expression directly, avoiding the need for an intermediate list.
- Example: Sum of squares from 0^2 to 99999^2 without storing all values.
"""

sum_of_squares = sum(x**2 for x in range(100000))
print(sum_of_squares)
"""
============================================
PYTHON ITERATORS & GENERATORS - QUICK REVISION
============================================

ITERATORS
---------
--------------------------------------------
VISUAL: ITERATOR EXECUTION FLOW
--------------------------------------------
Iterable → iter() → Iterator object
Iterator object → next() → Next element → next() → Next element ...
                → StopIteration (when no more items)

Example:"""
my_list = [1, 2, 3]
my_iter = iter(my_list)
print(next(my_iter))  # 1
print(next(my_iter))  # 2
"""
--------------------------------------------
GENERATORS
--------------------------------------------
VISUAL: GENERATOR EXECUTION FLOW
--------------------------------------------
Call generator() → Generator object created
   ↓
First next() → Executes until first yield → returns value, pauses
   ↓
Next next() → Resumes from paused point → runs until next yield
   ↓
Repeats until function ends → StopIteration raised

Example:"""
def count_to_three():
    yield 1
    yield 2
    yield 3
g = count_to_three()
print(next(g))  # 1
"""
Generator Expressions:
    - Similar to list comprehension but uses ().
    - Memory efficient: values generated on demand.

"""

# KEY DIFFERENCES

"""
-----------------------------------------------------------------------------------------
| Aspect            | Iterator                       | Generator                        |
|-------------------|--------------------------------|----------------------------------|
| Creation          | Class with __iter__ & __next__ | Function with 'yield'            |
| Syntax            | More code, manual management   | Less code, automatic handling    |
| Memory Efficiency | May store full data in memory  | Produces values one at a time    |
| Ease of Use       | Manual state handling required | State saved automatically        |
-----------------------------------------------------------------------------------------

------------------------------------
4. SUMMARY:
------------------------------------
- **All generators are iterators**, but not all iterators are generators.
- Use generators when you want to process large data lazily without loading it entirely into memory.
"""