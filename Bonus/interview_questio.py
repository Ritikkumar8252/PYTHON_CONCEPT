# ✅ Topics Already Completed:
# -->  Strings (40 Q&A)
# -->  Lists (40 Q&A)
# -->  Dictionaries (40 Q&A)
# -->  Sets (40 Q&A)
# -->  Tuples (40 Q&A)
# -->  Functions & Recursion (40 Q&A)
# -->  File Input/Output (40 Q&A)
# -->  OOPs (Object-Oriented Programming) (40 Q&A)
# -->  Lambda, Map, Filter, Reduce (40 Q&A)
# -->  Memory Management (40 Q&A)
# -->  Exception Handling (40 Q&A)
# -->  Modules and Packages (40 Q&A)
# -->  Iterators & Generators (40 Q&A)
# -->  Decorators (40 Q&A)

"""📌 Pending (from my earlier list):
-> Multithreading & Multiprocessing
-> Regular Expressions (re module)
-> Database Connectivity (SQLite/MySQL basics)
-> Python Virtual Environment & PIP
-> Advanced Python (Metaclasses, Context Managers, etc.)"""
# ===================================
#  Python String Interview Q&A
# ===================================
"""
1. What is a string in Python?
   - A string is a sequence of characters enclosed in quotes (single, double, or triple).
   - Example: s = "Hello"

2. How do you create multi-line strings?
   - Using triple quotes ('''...''' or ""..."").
   - Example: s = ""This is
   a multi-line string""

3. Why are strings immutable in Python?
   - Once created, string objects cannot be modified.
   - Any change creates a new string in memory.

4. Difference between single, double, and triple quotes?
   - Single ('...') and double ("...") are same for strings.
   - Triple quotes ('''...''' or ""..."") are used for multi-line strings and docstrings.

5. How do you find the length of a string?
   - Using len() function.
   - Example: len("Hello") → 5

6. Explain positive and negative indexing in strings.
   - Positive index starts from 0 (left to right).
   - Negative index starts from -1 (right to left).
   - Example: s = "Python"; s[0] = 'P'; s[-1] = 'n'

7. How does slicing work in Python?
   - Syntax: string[start:end:step]
   - Example: "Python"[1:4] → "yth"

8. What happens if you slice beyond the length of the string?
   - No error; Python adjusts automatically.
   - Example: "Hi"[0:10] → "Hi"

9. How do you reverse a string using slicing?
   - By using step = -1.
   - Example: "Python"[::-1] → "nohtyP"

10. Can slicing modify the original string? Why or why not?
    - No, because strings are immutable.
    - Slicing creates a new string.

11. Difference between + and join() for concatenation.
    - '+' creates a new string for every concatenation (less efficient).
    - 'join()' is optimized for joining multiple strings.
    - Example: " ".join(["a", "b"]) → "a b"

12. What is string repetition? Give an example.
    - Using '*' operator to repeat strings.
    - Example: "Hi" * 3 → "HiHiHi"

13. How do you compare two strings in Python?
    - Using comparison operators (==, !=, <, >).
    - Example: "abc" < "abd" → True (lexicographic order)

14. How are min() and max() used on strings?
    - Return smallest/largest character based on ASCII value.
    - Example: min("abc") → 'a'; max("abc") → 'c'

15. Explain membership operators in and not in for strings.
    - Check if substring exists inside string.
    - Example: "py" in "python" → True

16. Difference between isalpha(), isdigit(), and isalnum().
    - isalpha(): True if all chars are alphabets.
    - isdigit(): True if all chars are digits.
    - isalnum(): True if all chars are letters or digits.

17. Difference between capitalize(), title(), and upper().
    - capitalize(): First character uppercase, rest lowercase.
    - title(): First letter of each word uppercase.
    - upper(): Converts entire string to uppercase.

18. Difference between split(), rsplit(), and splitlines().
    - split(): Splits from left, by default on whitespace.
    - rsplit(): Splits from right.
    - splitlines(): Splits on newline characters.

19. How does replace() work in strings?
    - Replaces all or specified occurrences of a substring.
    - Example: "hello".replace("l","L") → "heLLo"

20. Difference between startswith() and endswith().
    - startswith(): Checks if string begins with substring.
    - endswith(): Checks if string ends with substring.

21. Difference between find(), rfind(), index(), and rindex().
    - find(): First occurrence, returns -1 if not found.
    - rfind(): Last occurrence, returns -1 if not found.
    - index(): First occurrence, raises ValueError if not found.
    - rindex(): Last occurrence, raises ValueError if not found.

22. How do you count occurrences of a substring in a string?
    - Using count() method.
    - Example: "banana".count("a") → 3

23. What happens if you search for a substring that doesn’t exist?
    - find() returns -1.
    - index() raises ValueError.

24. Explain how in works internally for substring checking.
    - It scans through string and checks for substring presence.
    - Example: "py" in "python" → True

25. What’s the difference between substring search and regex search?
    - Substring search (find/in) looks for exact matches.
    - Regex search (re module) matches complex patterns.

26. What is a raw string and where is it used?
    - Prefix with 'r' to ignore escape sequences.
    - Example: r"\n" → keeps \n instead of newline.
    - Commonly used in regex and file paths.

27. Explain string interning in Python.
    - Python stores some strings in memory for reuse.
    - Example: a = "hello"; b = "hello"; a is b → True

28. How are strings stored in memory (Unicode representation)?
    - Python stores strings as Unicode (UTF-8/UTF-16 depending on platform).
    - Each character is represented by a Unicode code point.

29. Difference between byte strings and Unicode strings in Python?
    - str: Unicode characters (default in Python 3).
    - bytes: Raw 8-bit values, prefix with b"".
    - Example: b"hello" vs "hello"

30. How do escape sequences work in strings?
    - Special backslash sequences for formatting.
    - Example: \n = newline, \t = tab, \\ = backslash.

31. What are the different ways to format strings in Python?
    - f-strings: f"Hello {name}"
    - format(): "Hello {}".format(name)
    - % formatting: "Hello %s" % name

32. Difference between f-strings, format(), and % formatting.
    - f-strings: Fastest, most readable (Python 3.6+).
    - format(): More flexible, works in older versions.
    - %: Old style formatting.

33. How do you align strings (left, right, center)?
    - Using format specifiers or ljust(), rjust(), center().
    - Example: "Hi".center(10) → "    Hi    "

34. How do you convert a string into a list of characters?
    - Using list().
    - Example: list("abc") → ['a','b','c']

35. How do you convert numbers to strings and vice versa?
    - To string: str(123) → "123"
    - To number: int("123") → 123, float("12.3") → 12.3

36. Why does "a"*0 return an empty string?
    - Repetition operator returns empty string if multiplied by 0.

37. What is the result of "abc" == "ab" + "c"?
    - True, because both evaluate to same value "abc".

38. Does "abc" is "abc" always return True? Why or why not?
    - Often True due to string interning, but not guaranteed for all strings.

39. Why is "".join(["a","b","c"]) more efficient than "a" + "b" + "c"?
    - join() is optimized for concatenating multiple strings.
    - '+' creates a new object each time (inefficient for many strings).

40. How do you check if a string is a palindrome without using loops?
    - By comparing string with its reverse.
    - Example: s == s[::-1]
"""
# ================================
#  Python List Interview Q&A
# ================================
"""
1. What is a list in Python?
   - A list is an ordered, mutable collection of items.
   - Can store mixed data types (int, str, float, etc.).
   - Example: lst = [1, "a", 3.5]

2. How are lists different from arrays?
   - Lists can hold mixed data types.
   - Arrays (from array module) require all elements of the same type.
   - Lists are more flexible but less memory efficient.

3. How do you create an empty list?
   - Using [] or list().
   - Example: lst1 = []; lst2 = list()

4. How are lists indexed in Python?
   - Lists use 0-based indexing.
   - Negative indices access from the end.
   - Example: lst = [10,20,30]; lst[-1] → 30

5. What is list slicing?
   - Extracting a sublist using [start:end:step].
   - Example: [1,2,3,4][1:3] → [2,3]

6. Are lists mutable or immutable?
   - Lists are mutable.
   - Elements can be changed after creation.

7. How do you add elements to a list?
   - append(): Adds one element at end.
   - extend(): Adds elements from another list.
   - insert(): Adds element at a given index.

8. Difference between append() and extend().
   - append(): Adds a single object as one element.
   - extend(): Adds elements of another iterable.
   - Example: [1,2].append([3,4]) → [1,2,[3,4]]
     [1,2].extend([3,4]) → [1,2,3,4]

9. How do you remove elements from a list?
   - remove(value): Removes first occurrence of value.
   - pop(index): Removes and returns element at index.
   - del: Deletes element by index or entire list.
   - clear(): Removes all elements.

10. Difference between pop() and remove().
    - pop(): Removes by index, returns removed element.
    - remove(): Removes by value, returns nothing.

11. How do you find length of a list?
    - Using len().
    - Example: len([1,2,3]) → 3

12. How do you sort a list?
    - sort(): Sorts in place, returns None.
    - sorted(): Returns new sorted list.
    - Example: sorted([3,1,2]) → [1,2,3]

13. Difference between sort() and sorted().
    - sort(): Modifies original list.
    - sorted(): Creates a new list.

14. How do you reverse a list?
    - reverse(): Reverses list in place.
    - slicing: lst[::-1] creates a reversed copy.

15. How do you copy a list?
    - Using copy(), slicing, or list().
    - Example: new = old.copy()

16. Difference between shallow copy and deep copy in lists.
    - shallow copy: Copies references of nested objects.
    - deep copy: Recursively copies all objects.
    - Example: copy.copy() vs copy.deepcopy()

17. How do you check membership in a list?
    - Using in and not in.
    - Example: 3 in [1,2,3] → True

18. What happens if you multiply a list?
    - Repeats list elements.
    - Example: [1,2]*3 → [1,2,1,2,1,2]

19. How do you iterate over a list?
    - For loop or comprehension.
    - Example: for x in lst: print(x)

20. What are list comprehensions?
    - A concise way to create lists using [expression for item in iterable].
    - Example: [x*x for x in range(5)] → [0,1,4,9,16]

21. Can lists hold duplicate values?
    - Yes, lists allow duplicates.

22. How do you merge two lists?
    - Using + operator or extend().
    - Example: [1,2]+[3,4] → [1,2,3,4]

23. How do you find the index of an element?
    - Using index().
    - Example: [10,20,30].index(20) → 1

24. What happens if element not found in index()?
    - Raises ValueError.

25. How do you count occurrences of an element?
    - Using count().
    - Example: [1,2,2,3].count(2) → 2

26. How do you remove duplicates from a list?
    - Convert to set then back to list.
    - Example: list(set([1,2,2,3])) → [1,2,3]

27. Difference between list() and [] for list creation?
    - Functionally same, [] is faster.

28. How do you find min and max in a list?
    - Using min() and max().
    - Example: min([5,2,9]) → 2

29. How do you check if a list is empty?
    - Using if not lst: or len(lst) == 0

30. Can lists be nested?
    - Yes, lists can contain other lists.
    - Example: [[1,2],[3,4]]

31. How do you flatten a nested list?
    - Using comprehension or itertools.chain().
    - Example: [x for sub in [[1,2],[3,4]] for x in sub]

32. How do you filter elements from a list?
    - Using comprehension or filter().
    - Example: [x for x in [1,2,3,4] if x%2==0] → [2,4]

33. How do you find common elements between two lists?
    - Using set intersection.
    - Example: list(set(a)&set(b))

34. Difference between is and == for lists.
    - is: Checks if same object in memory.
    - ==: Checks if values are equal.

35. Can lists be used as dictionary keys?
    - No, because lists are mutable and unhashable.

36. How do you remove all elements from a list?
    - clear() or lst[:] = []

37. How do you copy only a portion of a list?
    - Using slicing.
    - Example: lst[2:5]

38. Difference between list comprehension and generator expression.
    - list comprehension: Creates list in memory.
    - generator expression: Produces items lazily using ().

39. How does Python internally store lists?
    - Lists are dynamic arrays.
    - They over-allocate memory for efficiency.

40. What are some common errors with lists?
    - IndexError: Accessing index out of range.
    - ValueError: Removing element not in list.
    - TypeError: Using unhashable types in set conversion.
"""
# ===================================
#  Python Dictionary Interview Q&A
# ===================================
"""
1. What is a dictionary in Python?
   - A dictionary is an unordered, mutable collection of key-value pairs.
   - Example: d = {"name": "Ritik", "age": 21}

2. What are dictionary keys and values?
   - Keys: Unique identifiers (must be immutable).
   - Values: Data associated with keys (can be any type).

3. How do you create a dictionary?
   - Using {} or dict().
   - Example: d1 = {"a": 1, "b": 2}, d2 = dict(x=10, y=20)

4. What types can be used as dictionary keys?
   - Immutable types: strings, numbers, tuples.
   - Lists and sets cannot be keys (they’re mutable).

5. Can dictionary values be duplicated?
   - Yes, values can repeat.
   - Keys must be unique.

6. How do you access dictionary values?
   - Using keys: d["name"] → "Ritik"
   - Using get(): d.get("name")

7. Difference between [] and get() for accessing?
   - [] raises KeyError if key doesn’t exist.
   - get() returns None (or default value) if key not found.

8. How do you add or update dictionary items?
   - d["new_key"] = value
   - Updates value if key exists, adds if not.

9. How do you remove items from a dictionary?
   - pop(key): Removes and returns value.
   - popitem(): Removes and returns last key-value pair.
   - del d[key]: Removes key-value by key.
   - clear(): Removes all items.

10. What happens if you pop a non-existing key?
    - Raises KeyError, unless a default is provided.

11. How do you check if a key exists in a dictionary?
    - Using in operator.
    - Example: "name" in d → True

12. How do you get all keys, values, and items?
    - keys(): Returns all keys.
    - values(): Returns all values.
    - items(): Returns key-value pairs as tuples.

13. Are dictionaries ordered in Python?
    - Since Python 3.7+, dictionaries maintain insertion order.

14. How do you iterate over a dictionary?
    - For keys: for k in d:
    - For values: for v in d.values():
    - For key-value pairs: for k,v in d.items():

15. How do you copy a dictionary?
    - Using copy() or dict().
    - Example: new_d = d.copy()

16. Difference between shallow copy and deep copy in dictionaries.
    - Shallow copy: Copies top-level structure, references nested objects.
    - Deep copy: Recursively copies all objects.
    - Example: copy.copy() vs copy.deepcopy()

17. How do you merge two dictionaries?
    - Using update().
    - Example: d1.update(d2)
    - In Python 3.9+: d3 = d1 | d2

18. What happens if two dicts have same key during merge?
    - The value from the second dictionary overwrites the first.

19. How do you create a dictionary from two lists?
    - Using zip().
    - Example: dict(zip(keys, values))

20. How do you create a dictionary with default values?
    - Using fromkeys().
    - Example: dict.fromkeys(["a","b"], 0) → {"a":0, "b":0}

21. How do you get a value with a default if key not found?
    - get(key, default_value).
    - Example: d.get("x", 100)

22. Difference between setdefault() and get().
    - get(): Returns value if key exists, else default.
    - setdefault(): Same, but also inserts key with default if not found.

23. Can a dictionary have nested dictionaries?
    - Yes, dictionaries can hold dictionaries.
    - Example: {"student": {"name": "Ritik", "age": 21}}

24. How do you update a value in a nested dictionary?
    - Access using keys.
    - Example: d["student"]["age"] = 22

25. How do you remove all items from a dictionary?
    - clear()

26. How do you find the length of a dictionary?
    - len(d) → number of key-value pairs.

27. Can you use a dictionary as a key in another dictionary?
    - No, because dicts are mutable (unhashable).

28. How do you sort a dictionary by keys?
    - sorted(d.keys())
    - Example: {k: d[k] for k in sorted(d)}

29. How do you sort a dictionary by values?
    - sorted(d.items(), key=lambda x: x[1])

30. How do you invert a dictionary (swap keys and values)?
    - {v: k for k,v in d.items()}
    - Works only if values are hashable and unique.

31. What is a dictionary comprehension?
    - Concise way to create dictionaries.
    - Example: {x: x*x for x in range(5)}

32. How do you filter a dictionary?
    - Using comprehension.
    - Example: {k:v for k,v in d.items() if v > 10}

33. Difference between is and == for dictionaries.
    - is: Checks if same object in memory.
    - ==: Checks if contents are equal.

34. What happens if you use an unhashable type as a key?
    - Raises TypeError.

35. Are dictionary lookups fast?
    - Yes, average O(1) time due to hash tables.

36. What is a hash collision in dictionary?
    - When two keys produce the same hash.
    - Python handles it internally using open addressing.

37. How are dictionaries stored internally?
    - Implemented as hash tables (key → hash → index → value).

38. Can you use comprehension to merge dictionaries?
    - Yes.
    - Example: {k:v for d in (d1,d2) for k,v in d.items()}

39. How do you remove a key without error if it doesn’t exist?
    - pop(key, None) → safely removes if exists.

40. What are common dictionary errors?
    - KeyError: Accessing non-existing key with [].
    - TypeError: Using unhashable types as keys.
    - RuntimeError: Changing dict size while iterating.
"""
# =============================
#  Python Set Interview Q&A
# =============================
"""
1. What is a set in Python?
   - A set is an unordered collection of unique, immutable elements.

2. How do you create a set?
   - Using {} or set().
   - Example: {1,2,3}, set([1,2,3])

3. Can sets contain duplicate elements?
   - No, sets automatically remove duplicates.

4. What types of elements can a set contain?
   - Immutable (hashable) types only: numbers, strings, tuples.
   - Lists and dicts cannot be added.

5. What is the difference between {} and set()?
   - {} creates an empty dictionary.
   - set() creates an empty set.

6. Are sets ordered?
   - No, sets are unordered (insertion order not guaranteed before Python 3.7).
   - Iteration order may differ.

7. How do you add elements to a set?
   - add(): Adds single element.
   - update(): Adds multiple elements.

8. What happens if you add a duplicate element?
   - It is ignored; set remains unchanged.

9. How do you remove elements from a set?
   - remove(x): Removes element, raises KeyError if not found.
   - discard(x): Removes element, no error if not found.
   - pop(): Removes and returns an arbitrary element.

10. How do you clear a set?
    - clear() → removes all elements.

11. How do you find the length of a set?
    - len(s) → number of elements.

12. How do you check if an element exists in a set?
    - Using in operator: x in s

13. Can sets contain mutable objects?
    - No, only immutable (hashable) elements allowed.

14. What are frozen sets?
    - Immutable sets created using frozenset().
    - Example: fs = frozenset([1,2,3])

15. Difference between set and frozenset.
    - set: Mutable, can add/remove elements.
    - frozenset: Immutable, hashable, can be used as dict key.

16. How do you perform union of sets?
    - s1 | s2 or s1.union(s2)

17. How do you perform intersection of sets?
    - s1 & s2 or s1.intersection(s2)

18. How do you perform difference of sets?
    - s1 - s2 or s1.difference(s2)

19. How do you perform symmetric difference of sets?
    - s1 ^ s2 or s1.symmetric_difference(s2)

20. What is subset in sets?
    - s1 ⊆ s2 → All elements of s1 are in s2.
    - Check: s1.issubset(s2)

21. What is superset in sets?
    - s1 ⊇ s2 → All elements of s2 are in s1.
    - Check: s1.issuperset(s2)

22. How do you check if two sets are disjoint?
    - disjoint() → Returns True if no common elements.

23. How do you copy a set?
    - Using copy(): new_set = s.copy()

24. Difference between shallow and deep copy for sets.
    - copy() is shallow: copies references, not nested objects.
    - For deep copy: use copy.deepcopy()

25. Can sets contain other sets?
    - Normal sets cannot, but frozensets can be elements of a set.

26. How do you iterate over a set?
    - for element in s: print(element)

27. Can you index or slice a set?
    - No, sets are unordered and do not support indexing/slicing.

28. How do you convert list to set?
    - set([elements]) → removes duplicates.

29. How do you convert set to list?
    - list(s)

30. What is the time complexity of membership test in set?
    - Average O(1), because sets use hash tables.

31. What happens if you try to access set elements by index?
    - Raises TypeError.

32. How do you find the maximum and minimum element in a set?
    - max(s), min(s) → valid only if elements are comparable.

33. How do you find the sum of all set elements?
    - sum(s) → valid only if numeric.

34. How do you create an immutable set?
    - frozenset(iterable)

35. How do you remove multiple elements from a set?
    - Using difference_update(): s1.difference_update(s2)

36. How do you keep only common elements in a set?
    - intersection_update(): s1.intersection_update(s2)

37. How do you remove elements found in another set?
    - difference_update(): s1.difference_update(s2)

38. How do you keep only elements not common to two sets?
    - symmetric_difference_update(): s1.symmetric_difference_update(s2)

39. Difference between remove() and discard().
    - remove(): Raises KeyError if element not found.
    - discard(): Does nothing if element not found.

40. Common errors with sets.
    - TypeError: Adding unhashable types (list, dict).
    - KeyError: Removing non-existing element with remove().
    - TypeError: Indexing set elements.
"""
# ===============================
#  Python Tuple Interview Q&A
# ===============================
"""
1. What is a tuple in Python?
   - A tuple is an ordered, immutable collection of elements.

2. How do you create a tuple?
   - Using parentheses () or tuple().
   - Example: (1,2,3), tuple([1,2,3])

3. Can tuples contain duplicate elements?
   - Yes, duplicates are allowed.

4. Can tuples store different data types?
   - Yes, tuples can hold mixed types (int, str, list, etc.).

5. How do you create a single-element tuple?
   - By adding a comma: (5,) not (5).

6. What is the difference between list and tuple?
   - List: Mutable, slower, more memory.
   - Tuple: Immutable, faster, memory efficient.

7. Are tuples ordered?
   - Yes, tuples maintain insertion order.

8. Can tuples be modified?
   - No, tuples are immutable.

9. How do you access elements in a tuple?
   - Using indexing and slicing: t[0], t[1:3]

10. Can tuples be nested?
    - Yes, tuples can contain other tuples or lists.

11. How do you concatenate tuples?
    - Using + operator: t1 + t2

12. How do you repeat tuples?
    - Using * operator: t * 3

13. Can tuples be empty?
    - Yes, empty tuple = ()

14. How do you find the length of a tuple?
    - len(t)

15. How do you check if an element exists in a tuple?
    - Using in operator: x in t

16. Can tuples contain mutable objects?
    - Yes, tuples can contain lists, but the list inside is still mutable.

17. How do you unpack a tuple?
    - a, b, c = (1,2,3)

18. What is extended unpacking in tuples?
    - Using * to capture remaining elements.
    - Example: a, *b, c = (1,2,3,4,5) → a=1, b=[2,3,4], c=5

19. How do you swap variables using tuples?
    - a, b = b, a

20. What are tuple methods available?
    - count(x): Count occurrences.
    - index(x): Return first index of x.

21. How do you find max and min in a tuple?
    - max(t), min(t)

22. How do you convert list to tuple?
    - tuple(list_obj)

23. How do you convert tuple to list?
    - list(tuple_obj)

24. How do you sort a tuple?
    - sorted(t) → returns a list.
    - Tuples themselves cannot be sorted in place.

25. Can tuples be used as dictionary keys?
    - Yes, if tuple contains only immutable elements.

26. Can tuples be used in sets?
    - Yes, tuples can be set elements if all elements inside are immutable.

27. Are tuples hashable?
    - Yes, if all elements are immutable.

28. How do you find index of an element in a tuple?
    - t.index(x)

29. What happens if you search for a non-existing element with index()?
    - Raises ValueError.

30. How do you count frequency of elements in a tuple?
    - t.count(x)

31. How do you reverse a tuple?
    - t[::-1]

32. How do you slice a tuple?
    - t[start:end:step]

33. How do you check memory usage of tuples vs lists?
    - Using sys.getsizeof()

34. Why are tuples faster than lists?
    - Because they are immutable and need less memory for management.

35. When should you use tuples instead of lists?
    - When data should not change (constants, dictionary keys).

36. How do you create a tuple without parentheses?
    - Using comma: t = 1,2,3

37. What is tuple packing?
    - Packing multiple values into a tuple.
    - Example: t = 1,2,3

38. What is tuple unpacking?
    - Extracting values from a tuple into variables.
    - Example: a,b,c = t

39. Can a tuple contain another tuple?
    - Yes, tuples can be nested.

40. Common errors with tuples.
    - TypeError: Modifying tuple element.
    - ValueError: Searching with index() for non-existing element.
    - TypeError: Concatenating tuple with non-tuple type.
"""
# ====================================
#  Python Functions & Recursion Q&A
# ====================================
"""
1. What is a function in Python?
   - A block of reusable code that performs a specific task.

2. How do you define a function in Python?
   - Using def keyword.
   - Example: def add(a, b): return a + b

3. How do you call a function?
   - By using its name followed by parentheses: add(2,3)

4. What are function parameters and arguments?
   - Parameters: Variables in function definition.
   - Arguments: Actual values passed to function.

5. What are default arguments?
   - Parameters with default values.
   - Example: def greet(name="Guest"): print("Hello", name)

6. What are keyword arguments?
   - Passing arguments by parameter name.
   - Example: greet(name="Ritik")

7. What are positional arguments?
   - Arguments passed in order of parameters.
   - Example: add(5,10)

8. What is variable-length argument (*args)?
   - Allows passing multiple positional arguments.
   - Example: def fun(*args): print(args)

9. What is variable-length keyword argument (**kwargs)?
   - Allows passing multiple keyword arguments.
   - Example: def fun(**kwargs): print(kwargs)

10. Difference between *args and **kwargs.
    - *args: Tuple of arguments.
    - **kwargs: Dictionary of arguments.

11. What is recursion?
    - A function calling itself to solve a problem.

12. What are the two parts of recursion?
    - Base case: Stops recursion.
    - Recursive case: Function calls itself.

13. Give an example of recursion.
    - Factorial: def fact(n): return 1 if n==0 else n*fact(n-1)

14. What is the base case in recursion?
    - A condition to stop recursion, prevents infinite loop.

15. What happens if recursion has no base case?
    - Causes infinite recursion and RecursionError.

16. What is tail recursion?
    - Recursive call is the last operation in the function.

17. Does Python optimize tail recursion?
    - No, Python does not support tail recursion optimization.

18. What is the maximum recursion depth in Python?
    - Default: ~1000 (sys.getrecursionlimit()).

19. How to change recursion limit?
    - sys.setrecursionlimit(new_limit)

20. Difference between recursion and iteration.
    - Recursion: Function calls itself.
    - Iteration: Uses loops.
    - Recursion is simpler but less memory efficient.

21. When should recursion be used?
    - When problem can be divided into smaller similar subproblems
      (factorial, Fibonacci, tree traversal).

22. What are anonymous functions (lambda)?
    - Functions defined without name using lambda keyword.
    - Example: square = lambda x: x*x

23. Difference between def and lambda functions.
    - def: Named, multi-line, reusable.
    - lambda: Anonymous, single expression, short-lived.

24. What is a docstring in functions?
    - String used to describe a function.
    - Example: def fun(): '''This is a docstring'''

25. What is the return statement in Python?
    - Used to return a value from a function.

26. Can a function return multiple values?
    - Yes, using tuple.
    - Example: return a, b

27. Can functions be passed as arguments?
    - Yes, functions are first-class objects.

28. Can a function return another function?
    - Yes, functions can return functions (closures).

29. What are higher-order functions?
    - Functions that take other functions as arguments or return them.
    - Example: map(), filter(), reduce()

30. What are built-in higher-order functions in Python?
    - map(), filter(), reduce(), sorted() with key.

31. What are recursive problems commonly asked in interviews?
    - Factorial, Fibonacci, Tower of Hanoi, Binary search, Tree traversal.

32. Difference between local and global variables in functions.
    - Local: Defined inside function.
    - Global: Defined outside function.

33. How to use global variables inside a function?
    - Using global keyword.

34. What is the nonlocal keyword in Python?
    - Used in nested functions to modify variable from enclosing scope.

35. What are nested functions?
    - Functions defined inside other functions.

36. What are closures in Python?
    - Functions that capture variables from enclosing scope.

37. What is a recursive data structure?
    - A structure defined in terms of itself (like linked list, tree).

38. Advantages of recursion.
    - Code simplicity, easy for divide-and-conquer problems.

39. Disadvantages of recursion.
    - High memory use, slower due to function calls, recursion limit.

40. Common function and recursion errors.
    - TypeError: Wrong number of arguments.
    - NameError: Undefined function.
    - RecursionError: Exceeding recursion depth.
    - SyntaxError: Incorrect def syntax.
"""
# =====================================
#  Python File Input & Output (I/O) Q&A
# =====================================
"""
1. What is file handling in Python?
   - File handling allows reading from and writing to files stored on disk.

2. How do you open a file in Python?
   - Using open() function.
   - Example: f = open("data.txt", "r")

3. What are different file modes in Python?
   - "r": Read (default).
   - "w": Write (overwrites).
   - "a": Append.
   - "x": Create new file.
   - "b": Binary mode.
   - "t": Text mode (default).
   - "+": Read and write.

4. What happens if you open a file in "w" mode?
   - It creates a new file or overwrites an existing file.

5. What happens if you open a file in "a" mode?
   - Appends content at the end of the file without erasing existing data.

6. What is the difference between text and binary modes?
   - Text mode: Handles string data.
   - Binary mode: Handles raw bytes (images, videos, executables).

7. How do you read the entire file at once?
   - Using read(): f.read()

8. How do you read one line at a time?
   - Using readline(): f.readline()

9. How do you read all lines as a list?
   - Using readlines(): f.readlines()

10. How do you write to a file?
    - Using write() or writelines().
    - Example: f.write("Hello World")

11. What is the difference between write() and writelines()?
    - write(): Writes a string.
    - writelines(): Writes a list of strings (no newline added automatically).

12. How do you close a file in Python?
    - f.close()

13. Why is it important to close files?
    - To free system resources and ensure data is saved properly.

14. What is the with statement in file handling?
    - Context manager that automatically closes the file.
    - Example: with open("data.txt") as f: print(f.read())

15. Difference between using with and normal open().
    - with handles closing automatically, even if an error occurs.

16. How do you check the current file position?
    - f.tell()

17. How do you change the file pointer position?
    - f.seek(offset, whence)

18. What are whence values in seek()?
    - 0: Beginning of file (default).
    - 1: Current position.
    - 2: End of file.

19. How do you read a file line by line efficiently?
    - Using a loop:
      for line in f:
          print(line)

20. What happens if you read a file that doesn’t exist?
    - Raises FileNotFoundError.

21. How do you create a new file?
    - Using "x" mode or open("file.txt", "w")

22. What happens if you use "x" mode on an existing file?
    - Raises FileExistsError.

23. How do you check if a file exists before opening?
    - Using os.path.exists("file.txt")

24. How do you delete a file in Python?
    - Using os.remove("file.txt")

25. How do you rename a file in Python?
    - Using os.rename("old.txt", "new.txt")

26. How do you work with directories in Python?
    - Using os and shutil modules.

27. What happens if you read a binary file in text mode?
    - You may get errors or corrupted data.

28. How do you open a binary file?
    - open("file.bin", "rb")

29. How do you write a binary file?
    - open("file.bin", "wb")

30. How do you append to a file?
    - open("file.txt", "a")

31. What is buffering in file I/O?
    - Temporary storage of data before actual writing/reading.

32. How do you flush a file buffer manually?
    - f.flush()

33. What is the difference between flush() and close()?
    - flush(): Writes buffer to file but keeps it open.
    - close(): Writes buffer and closes file.

34. How do you get file object properties?
    - f.name, f.mode, f.closed

35. How do you read specific number of bytes from a file?
    - f.read(n) → reads n characters/bytes.

36. How do you move file pointer to the beginning?
    - f.seek(0)

37. How do you truncate a file?
    - f.truncate(size) → reduces file size.

38. How do you handle file encoding in Python?
    - open("file.txt", "r", encoding="utf-8")

39. What are common errors in file handling?
    - FileNotFoundError, PermissionError, IsADirectoryError, UnsupportedOperation.

40. Best practices for file handling in Python.
    - Always use with statement.
    - Handle exceptions with try-except.
    - Close files properly.
    - Use appropriate encoding.
"""
# ====================================
#  Python OOP (Object-Oriented) Q&A
# ====================================
"""
1. What is OOP in Python?
   - OOP is a programming paradigm based on objects that encapsulate data and methods.

2. What are the four main principles of OOP?
   - Encapsulation, Abstraction, Inheritance, Polymorphism.

3. What is a class in Python?
   - A blueprint for creating objects.

4. What is an object in Python?
   - An instance of a class containing data (attributes) and behavior (methods).

5. How do you define a class in Python?
   - Using class keyword.
   - Example: class Student: pass

6. How do you create an object in Python?
   - obj = ClassName()

7. What is the __init__ method?
   - Constructor method that initializes object attributes.

8. What is self in Python class?
   - Refers to the current instance of the class.

9. What are instance variables?
   - Variables defined inside methods using self, unique to each object.

10. What are class variables?
    - Variables shared across all instances of a class.

11. How do you define a method in a class?
    - def method_name(self): ...

12. Difference between instance method, class method, and static method.
    - Instance: Operates on object data.
    - Class: Defined with @classmethod, takes cls as parameter.
    - Static: Defined with @staticmethod, no self/cls.

13. How do you create a class method?
    - Using @classmethod decorator.

14. How do you create a static method?
    - Using @staticmethod decorator.

15. What is encapsulation in OOP?
    - Bundling data and methods together, restricting direct access.

16. How to make variables private in Python?
    - Prefix with __ (double underscore).

17. What is name mangling in Python?
    - Internal renaming of private variables with _ClassName prefix.

18. What is inheritance in Python?
    - Creating a new class from an existing class to reuse code.

19. Types of inheritance in Python.
    - Single, Multiple, Multilevel, Hierarchical, Hybrid.

20. How do you inherit a class?
    - class Child(Parent): pass

21. How do you call parent class constructor in child class?
    - Using super().__init__()

22. What is method overriding?
    - Redefining a method in child class that exists in parent.

23. What is method overloading in Python?
    - Python does not support traditional overloading.
    - Achieved using default arguments or *args.

24. What is polymorphism?
    - Ability of different classes to define methods with same name but different behavior.

25. Example of polymorphism in Python.
    - len("hello") → 5, len([1,2,3]) → 3

26. What is abstraction in OOP?
    - Hiding implementation details, exposing only functionality.

27. How is abstraction achieved in Python?
    - Using abc module and abstract base classes.

28. What is an abstract class?
    - Class with abstract methods (methods without implementation).

29. Can we create an object of abstract class?
    - No, abstract classes cannot be instantiated.

30. What are magic methods in Python?
    - Special methods with double underscores like __init__, __str__, __add__.

31. What is operator overloading?
    - Redefining operator behavior using magic methods.
    - Example: __add__, __sub__

32. What is __str__ vs __repr__?
    - __str__: User-friendly string representation.
    - __repr__: Developer/debug representation.

33. What is multiple inheritance?
    - A class inheriting from more than one parent class.

34. What is the MRO (Method Resolution Order)?
    - The order in which Python looks for methods in inheritance hierarchy.
    - Checked using ClassName.mro()

35. What is super() in Python?
    - Function used to call parent class methods/constructors.

36. What is composition in OOP?
    - A design where one class contains objects of another class instead of inheriting.

37. Difference between is-a and has-a relationship.
    - is-a → Inheritance (Dog is an Animal).
    - has-a → Composition (Car has an Engine).

38. What is duck typing in Python OOP?
    - An object’s suitability is determined by its behavior (methods/attributes) rather than type.

39. What are metaclasses in Python?
    - Classes for classes, controlling class creation.

40. Common OOP errors in Python.
    - AttributeError: Accessing undefined attribute.
    - TypeError: Missing required arguments in constructor.
    - NotImplementedError: Abstract methods not overridden.
"""
# ====================================
#  Python Exception Handling Q&A
# ====================================
"""
1. What is an exception in Python?
   - An exception is an error that occurs during program execution and disrupts the flow.

2. Difference between error and exception.
   - Error: Problems in code (e.g., syntax error).
   - Exception: Runtime issues (e.g., ZeroDivisionError).

3. What is exception handling in Python?
   - A way to handle runtime errors gracefully using try-except blocks.

4. What are the keywords used in exception handling?
   - try, except, else, finally, raise.

5. What is the syntax of try-except block?
   - try:
         code
     except ExceptionType:
         handle error

6. Can you handle multiple exceptions in one block?
   - Yes, by using multiple except blocks or a tuple of exceptions.

7. What is the use of finally block?
   - Always executes, used for cleanup tasks like closing files.

8. What is the use of else block in exception handling?
   - Runs if no exception occurs in try block.

9. What is the default exception handler in Python?
   - If not handled, Python prints the exception and stops the program.

10. Example of handling multiple exceptions.
    - except (ValueError, TypeError) as e: print(e)

11. What is the hierarchy of exceptions in Python?
    - BaseException → Exception → Specific Exceptions.

12. What is ZeroDivisionError?
    - Raised when dividing a number by zero.

13. What is IndexError?
    - Raised when accessing invalid list/tuple index.

14. What is KeyError?
    - Raised when accessing invalid dictionary key.

15. What is ValueError?
    - Raised when function gets invalid argument.

16. What is TypeError?
    - Raised when operation is applied to incompatible types.

17. What is AttributeError?
    - Raised when attribute reference or assignment fails.

18. What is NameError?
    - Raised when variable is not defined.

19. What is FileNotFoundError?
    - Raised when trying to open a file that does not exist.

20. What is IOError / OSError?
    - Raised for input/output related errors like file issues.

21. What is ImportError?
    - Raised when an import fails.

22. What is ModuleNotFoundError?
    - Raised when a module cannot be found.

23. What is AssertionError?
    - Raised when assert statement fails.

24. What is RuntimeError?
    - Raised for errors that don’t belong to other categories.

25. What is StopIteration?
    - Raised to signal the end of an iterator.

26. What is KeyboardInterrupt?
    - Raised when user interrupts execution (Ctrl+C).

27. How do you raise an exception manually?
    - Using raise keyword.
    - Example: raise ValueError("Invalid input")

28. What is custom exception in Python?
    - User-defined exception by creating a class inheriting from Exception.

29. Example of custom exception.
    - class MyError(Exception): pass

30. Can we catch all exceptions?
    - Yes, using except Exception as e or except: but not recommended.

31. Difference between except Exception and except BaseException.
    - Exception: Catches standard exceptions.
    - BaseException: Catches all including KeyboardInterrupt, SystemExit.

32. What happens if no exception occurs in try block?
    - except is skipped, else runs if defined.

33. What happens if exception is not handled?
    - Program terminates with traceback.

34. What is traceback in Python?
    - Report showing sequence of calls leading to an exception.

35. How to print exception details?
    - except Exception as e: print(e)

36. What is the difference between raise and assert?
    - raise: Explicitly throws exception.
    - assert: Debugging tool that raises AssertionError if condition fails.

37. Can finally block override return statement?
    - Yes, if finally contains return, it overrides previous return.

38. What is exception chaining?
    - Linking exceptions using raise ... from syntax.

39. What is sys.exc_info()?
    - Returns info about the current exception (type, value, traceback).

40. Best practices in exception handling.
    - Catch specific exceptions.
    - Avoid bare except.
    - Use finally for cleanup.
    - Create custom exceptions for domain errors.
"""
# ====================================
#  Python Modules & Packages Q&A
# ====================================
"""
1. What is a module in Python?
   - A module is a file containing Python code (functions, classes, variables) with .py extension.

2. What is a package in Python?
   - A package is a collection of modules organized in a directory with __init__.py file.

3. Difference between module and package.
   - Module = single file (.py).
   - Package = directory of modules.

4. How do you import a module in Python?
   - Using import statement. Example: import math

5. How do you import a specific function from a module?
   - from math import sqrt

6. How do you rename a module while importing?
   - import numpy as np

7. What is the use of dir() function?
   - Lists all attributes and methods of a module.

8. How do you check module location?
   - print(module.__file__)

9. What is __name__ variable in Python modules?
   - Tells whether the file is run directly (__main__) or imported.

10. Why is __name__ == "__main__" used?
    - To ensure certain code runs only when file is executed directly, not when imported.

11. How do you create a custom module?
    - Write Python code in a .py file and import it.

12. How do you reload a module?
    - Using importlib.reload(module)

13. What is the standard library in Python?
    - A collection of pre-installed modules like math, os, sys, datetime.

14. What are third-party modules?
    - Modules not in standard library, installed via pip (e.g., numpy, pandas).

15. How do you install external modules?
    - pip install module_name

16. How do you list installed modules?
    - pip list

17. How do you check version of a module?
    - module.__version__

18. What is sys.path in Python?
    - A list of directories Python searches for modules.

19. How do you add custom path to sys.path?
    - import sys; sys.path.append("path/to/dir")

20. What is the role of __init__.py file?
    - Marks a directory as a package; can also initialize code.

21. What are namespace packages?
    - Packages without __init__.py, supported in Python 3.3+.

22. What is the difference between absolute and relative import?
    - Absolute: from package import module
    - Relative: from . import module

23. What are built-in modules in Python?
    - Predefined modules like os, sys, math, random, datetime.

24. How do you check all built-in modules?
    - help("modules")

25. What is import * in Python?
    - Imports all public names from a module, but not recommended.

26. What are private attributes in modules?
    - Names starting with _ are treated as private.

27. How do you create an alias for a function during import?
    - from math import sqrt as square_root

28. How do you prevent name conflicts when importing modules?
    - Use aliases or fully qualified names.

29. What is module caching?
    - Once a module is imported, it is stored in sys.modules and not reloaded unless explicitly reloaded.

30. What is __all__ in a module?
    - A list that defines what gets imported when using from module import *.

31. What is the difference between sys.modules and sys.path?
    - sys.modules = loaded modules.
    - sys.path = search locations for modules.

32. What is the role of importlib module?
    - Provides functions to import/reload modules programmatically.

33. Can a module contain executable code?
    - Yes, but usually placed under if __name__ == "__main__".

34. Can you import a package without __init__.py?
    - Yes, in Python 3.3+ using namespace packages.

35. What is the difference between module and script?
    - Script = Python file meant to be executed.
    - Module = Python file meant to be imported.

36. Can a package contain sub-packages?
    - Yes, packages can be nested.

37. What is the difference between pip and conda?
    - pip = Python package manager.
    - conda = Package manager + environment manager.

38. How do you uninstall a module?
    - pip uninstall module_name

39. How do you freeze requirements in Python?
    - pip freeze > requirements.txt

40. Best practices for modules and packages.
    - Use meaningful names.
    - Avoid circular imports.
    - Use relative imports within packages.
    - Keep modules focused on single responsibility.
"""
# ====================================
#  Python Iterators & Generators Q&A
# ====================================
"""
1. What is an iterator in Python?
   - An object that allows sequential access to elements using __iter__() and __next__().

2. What is the difference between iterable and iterator?
   - Iterable: Object that can be looped (list, tuple, str).
   - Iterator: Object returned by iter() with next() method.

3. How do you create an iterator from an iterable?
   - it = iter([1,2,3])

4. How do you get next element from an iterator?
   - next(it)

5. What happens when an iterator is exhausted?
   - Raises StopIteration exception.

6. Can you reuse an iterator?
   - No, once exhausted it cannot be reused.

7. Example of a custom iterator class.
   - Define __iter__() and __next__() methods.

8. What is a generator in Python?
   - A function that yields values one at a time using yield keyword.

9. Difference between return and yield.
   - return ends function, yield pauses and resumes execution.

10. What happens when generator function is called?
    - It returns a generator object, not executed immediately.

11. How do you get values from a generator?
    - Using next() or looping with for.

12. Can generator functions maintain state?
    - Yes, between yields the function retains state.

13. Example of generator function.
    - def gen(): yield 1; yield 2

14. What is a generator expression?
    - Like list comprehension but with parentheses.
    - Example: (x*x for x in range(5))

15. Difference between list comprehension and generator expression.
    - List comprehension creates full list in memory.
    - Generator expression produces values lazily.

16. Why are generators memory efficient?
    - They generate values on demand instead of storing all.

17. Can generators be infinite?
    - Yes, if implemented with while True.

18. What is send() in generators?
    - Allows sending values into generator to modify behavior.

19. What is throw() in generators?
    - Raises an exception inside a generator.

20. What is close() in generators?
    - Terminates generator execution.

21. What are advantages of generators?
    - Memory efficiency, lazy evaluation, pipeline processing.

22. What is itertools in Python?
    - Module providing functions to work with iterators.

23. Example of itertools.count().
    - Infinite counter: itertools.count(start=1)

24. Example of itertools.cycle().
    - Repeats elements of iterable infinitely.

25. Example of itertools.chain().
    - Combines multiple iterables into one.

26. What is itertools.islice()?
    - Iterator that slices an iterable without creating list.

27. How is map() related to iterators?
    - map() returns an iterator that applies function to iterable.

28. How is filter() related to iterators?
    - filter() returns iterator of elements passing a condition.

29. How is zip() related to iterators?
    - Combines multiple iterables into tuple pairs.

30. What is enumerate() in Python?
    - Iterator that returns index, value pairs.

31. Can generators be converted into lists?
    - Yes, using list(generator).

32. What is the difference between iterator and generator?
    - Iterator: class-based with __next__().
    - Generator: function-based using yield.

33. What is a coroutine in Python?
    - Special generator that can consume values with send().

34. What is yield from in Python?
    - Delegates part of generator to another generator.

35. Can generator functions have multiple yield statements?
    - Yes, yielding different values across calls.

36. What happens when generator is exhausted?
    - Raises StopIteration.

37. Can generators be reused?
    - No, once exhausted they must be recreated.

38. How to check if an object is iterable?
    - Using isinstance(obj, collections.abc.Iterable).

39. How to check if an object is iterator?
    - Using isinstance(obj, collections.abc.Iterator).

40. Best practices for iterators and generators.
    - Use generators for large datasets.
    - Prefer itertools for complex iterator patterns.
    - Avoid creating unnecessary lists in memory.
"""
# ====================================
#  Python Decorators Q&A
# ====================================
"""
1. What is a decorator in Python?
   - A decorator is a function that takes another function as input and extends its behavior without modifying it.

2. How are decorators implemented?
   - Using higher-order functions and the @decorator_name syntax.

3. What is a higher-order function?
   - A function that takes another function as argument or returns a function.

4. Example of a simple decorator.
   - def my_decorator(func): 
         def wrapper(): 
             print("Before"); func(); print("After") 
         return wrapper

5. How do you apply a decorator?
   - @my_decorator above a function definition.

6. Can decorators take arguments?
   - Yes, by adding another layer of function.

7. What is a function wrapper in decorators?
   - The inner function that executes additional code around the target function.

8. Can multiple decorators be applied to one function?
   - Yes, decorators can be stacked.

9. What is functools.wraps used for?
   - Preserves original function metadata (name, docstring).

10. What happens if functools.wraps is not used?
    - The decorated function may lose its identity and show wrapper’s name.

11. Can decorators return values?
    - Yes, wrapper functions can return values from the original function.

12. Example of decorator returning values.
    - def decorator(func):
          def wrapper(*a): return func(*a)+1
          return wrapper

13. What is a parameterized decorator?
    - A decorator that itself takes arguments.
    - Example: def repeat(n): def inner(func): ...

14. Can decorators be used on class methods?
    - Yes, applied to methods like normal functions.

15. What is @staticmethod and @classmethod?
    - Built-in decorators to define static and class methods.

16. What is @property decorator?
    - Converts method into attribute-like access.

17. What is setter decorator in Python?
    - @property_name.setter allows controlled modification of property.

18. Can you create decorators for classes?
    - Yes, a class can be decorated like a function.

19. What is a class-based decorator?
    - A decorator implemented as a class with __call__ method.

20. When to use class-based vs function-based decorators?
    - Class-based for stateful logic, function-based for simple cases.

21. Can decorators be used for logging?
    - Yes, to log function calls and arguments.

22. Can decorators be used for authentication?
    - Yes, commonly used in web frameworks like Flask/Django.

23. Example of decorator for timing a function.
    - Measure start and end time inside wrapper.

24. What is a nested decorator?
    - A decorator applied inside another decorator.

25. What is order of execution for stacked decorators?
    - Bottom decorator is applied first.

26. Can decorators handle exceptions?
    - Yes, wrapper can include try-except.

27. Can you apply decorators dynamically?
    - Yes, by passing function to decorator manually.

28. What is difference between decorator and context manager?
    - Decorator modifies function behavior, context manager manages resources with with keyword.

29. Can decorators modify function arguments?
    - Yes, wrapper can preprocess arguments.

30. Can decorators modify function return values?
    - Yes, wrapper can postprocess return values.

31. What is memoization?
    - Technique to cache results of expensive function calls, often done with decorators.

32. Example of built-in memoization decorator.
    - @functools.lru_cache

33. What is difference between decorator and wrapper function?
    - Decorator returns wrapper, wrapper is the actual function that executes.

34. Can decorators be used in recursion?
    - Yes, but wrapper must call func correctly to avoid issues.

35. What are built-in decorators in Python?
    - @staticmethod, @classmethod, @property, @functools.lru_cache

36. What is chaining decorators?
    - Applying multiple decorators in sequence.

37. Can decorators be applied to lambda functions?
    - Yes, but less common due to unnamed function.

38. How are decorators used in Flask/Django?
    - For routes, middleware, authentication, caching.

39. What is difference between decorator and metaclass?
    - Decorator modifies functions/classes at definition time.
    - Metaclass customizes class creation.

40. Best practices with decorators.
    - Use functools.wraps.
    - Keep wrappers clean and readable.
    - Avoid excessive nesting of decorators.
"""
# =================================================
#  Python Lambda, Map, Filter, Reduce Q&A
# =================================================
"""
1. What is a lambda function in Python?
   - An anonymous function defined using the keyword lambda.

2. Syntax of lambda function.
   - lambda arguments: expression

3. Example of a lambda function.
   - square = lambda x: x*x

4. Difference between def and lambda.
   - def creates named functions, lambda creates anonymous one-liners.

5. Can lambda have multiple arguments?
   - Yes, e.g. lambda x, y: x+y

6. Can lambda contain multiple expressions?
   - No, only a single expression.

7. Can lambda return values?
   - Yes, it returns the expression result automatically.

8. When should you use lambda functions?
   - For short, simple operations where defining def is unnecessary.

9. Are lambda functions faster than normal functions?
   - No, they are syntactic sugar for small functions.

10. Can lambdas be nested?
    - Yes, but readability suffers.

11. Can you assign a name to lambda?
    - Yes, but defeats purpose of anonymous function.

12. What are map(), filter(), reduce()?
    - Built-in functions for functional programming.

13. What does map() do?
    - Applies a function to every element of an iterable.

14. Example of map().
    - map(lambda x: x*2, [1,2,3]) → [2,4,6]

15. What does filter() do?
    - Filters elements of iterable based on condition.

16. Example of filter().
    - filter(lambda x: x%2==0, [1,2,3,4]) → [2,4]

17. What does reduce() do?
    - Applies function cumulatively to reduce iterable to single value.

18. Which module provides reduce()?
    - functools module.

19. Example of reduce().
    - reduce(lambda x,y: x+y, [1,2,3,4]) → 10

20. Difference between map() and filter().
    - map() transforms values, filter() selects values.

21. Difference between map() and reduce().
    - map() applies function to each element, reduce() aggregates to single value.

22. Can map and filter return lists?
    - In Python 3, they return iterators, convert using list().

23. What happens if lambda is used with no arguments?
    - Returns a constant function. Example: lambda: 5

24. Can lambda be used with sorted()?
    - Yes, as key function. Example: sorted(data, key=lambda x: x[1])

25. Can lambda be used with max() and min()?
    - Yes, with key parameter. Example: max(data, key=lambda x: x[1])

26. What is the difference between lambda and list comprehension?
    - Lambda defines function, comprehension creates iterable.

27. Which is better: filter() with lambda or list comprehension?
    - List comprehension is generally preferred for readability.

28. Can lambda functions capture variables?
    - Yes, they can use variables from enclosing scope.

29. Example of capturing variable.
    - multiplier = 2; f = lambda x: x*multiplier

30. What is partial function and how is it related?
    - functools.partial fixes some arguments of function, similar to lambda.

31. Can lambda functions be recursive?
    - Not directly, but possible using assignment to variable.

32. Can lambda have default arguments?
    - Yes, like normal functions. Example: lambda x=5: x*2

33. Can lambda accept variable arguments (*args, **kwargs)?
    - Yes, but uncommon.

34. Is lambda stored as function object?
    - Yes, of type function.

35. Can lambda be used inside map without defining separately?
    - Yes, common usage.

36. Example combining map and filter.
    - list(map(lambda x: x*2, filter(lambda x: x%2==0, range(5))))

37. Can reduce() work on empty list?
    - No, unless initializer is provided.

38. Why is reduce() less common in Python 3?
    - Because sum(), max(), min() often cover its use cases.

39. Can you replace lambda with def in map/filter/reduce?
    - Yes, by defining function separately.

40. Best practices for lambda, map, filter, reduce.
    - Use lambda for short functions.
    - Prefer list comprehensions for clarity.
    - Use reduce() only when built-in alternatives don’t exist.
"""
# =================================================
#  Python Memory Management Q&A
# =================================================
"""
1. What is memory management in Python?
   - The process of handling allocation and deallocation of memory automatically.

2. Who manages memory in Python?
   - Python Memory Manager and Garbage Collector.

3. What is the role of Python memory manager?
   - Allocates memory for objects and reclaims unused memory.

4. How is memory managed in Python?
   - Through private heap space.

5. What is a private heap in Python?
   - Area where all Python objects and data structures are stored.

6. Can users access private heap directly?
   - No, it's managed internally by Python interpreter.

7. What is Python's garbage collection?
   - Process of automatically deleting unused objects to free memory.

8. Which algorithm is used in Python garbage collection?
   - Reference counting + Generational garbage collection.

9. What is reference counting?
   - Each object keeps count of references; when count = 0, object is deleted.

10. Example of reference counting.
    - a = [1,2]; b = a → increases reference count.

11. What is a circular reference?
    - Two objects referencing each other, preventing deletion via reference count.

12. How does Python handle circular references?
    - With generational garbage collector.

13. What is a generation in garbage collection?
    - Group of objects categorized by their lifespan (0, 1, 2).

14. How many generations does Python GC use?
    - Three generations: 0 (young), 1 (survivors), 2 (long-lived).

15. What is gc module in Python?
    - Provides functions to interact with garbage collector.

16. Example of forcing garbage collection.
    - import gc; gc.collect()

17. Can garbage collection be disabled?
    - Yes, using gc.disable().

18. Can garbage collection be enabled again?
    - Yes, using gc.enable().

19. What is sys.getrefcount()?
    - Function to check reference count of an object.

20. Example of sys.getrefcount().
    - import sys; sys.getrefcount(10)

21. What is memory leak in Python?
    - When unused objects remain in memory due to references (often circular).

22. How to prevent memory leaks?
    - Break circular references, use weak references.

23. What are weak references?
    - References that don’t increase reference count (weakref module).

24. Example of weak reference.
    - import weakref; weakref.ref(obj)

25. What is pymalloc?
    - Python’s internal memory allocator for small objects.

26. What is object pooling in Python?
    - Reuse of objects like small integers and strings for efficiency.

27. Example of object pooling.
    - a = 10; b = 10 → same memory location.

28. How to check memory address of an object?
    - Using id(obj).

29. What is the difference between id() and memory address?
    - id() gives unique identifier, usually memory address in CPython.

30. What is memory fragmentation?
    - Small gaps in memory that can’t be reused efficiently.

31. How does Python reduce fragmentation?
    - By using object pooling and pymalloc.

32. What tools monitor memory usage?
    - sys, gc, tracemalloc, objgraph, memory_profiler.

33. What is tracemalloc?
    - Module to trace memory allocation.

34. Example of tracemalloc usage.
    - import tracemalloc; tracemalloc.start()

35. Can Python free memory back to OS?
    - Not always; freed memory may stay in Python heap.

36. Why doesn’t Python always release memory to OS?
    - To avoid frequent system calls and improve performance.

37. What is the role of del keyword?
    - Decreases reference count of an object.

38. Does del delete the object immediately?
    - Not always; only if reference count becomes zero.

39. What is memoryview in Python?
    - Object that allows access to memory of another object without copying.

40. Best practices for memory management in Python.
    - Use generators instead of lists for large data.
    - Use del to remove references.
    - Use weak references where needed.
    - Profile memory usage with tracemalloc/memory_profiler.
    - Avoid unnecessary large objects in memory.
"""
