# =============================================================
#   NumPy - Complete Notes : RITIK KUMAR                   
# -------------------------------------------------------------
#   Covers: Introduction → Advanced Topics
#   Includes: Inline docstrings & comments for quick revision
# =============================================================

"""
What is NumPy?
--------------
NumPy (Numerical Python) is a fundamental package for scientific computing in Python.
It provides:
  - Efficient array storage and operations.
  - Mathematical functions on arrays.
  - Tools for integrating C/C++ and Fortran code.
  - Useful linear algebra, Fourier transform, and random number capabilities.
"""
# Installation:
# -------------
# Install using pip if not already installed:
# pip install numpy

# Importing NumPy:
# ----------------
import numpy as np    # here you write 'import numpy' also but as np  it is alias (that is short version creat by user)



# ===============================================================================
# 📘 Comparison Between Python List and NumPy Array
# ===============================================================================
"""
🔹 Python List:
    - Built-in data structure in Python.
    - Can store multiple data types (int, float, str, etc.).
    - Less efficient for numerical and scientific computations.
    - Operations like addition or multiplication are not element-wise by default.
    - Good for general-purpose programming.

🔹 NumPy Array:
    - Comes from the NumPy library (must install and import: `pip install numpy`).
    - Supports only one data type per array (homogeneous).
    - Optimized for mathematical operations and numerical computation.
    - Provides vectorized operations and broadcasting (no explicit loops needed).
    - Used in data science, machine learning, scientific computing, etc.
"""
# ===============================================================================
# 📊 Table: Python List vs NumPy Array
# ===============================================================================
"""
| Feature                    | Python List            | NumPy Array                   |
|----------------------------|------------------------|-------------------------------|
| Library Required           | ❌ No                  | ✅ Yes (NumPy)               |
| Data Type                  | Mixed (heterogeneous)  | Single (homogeneous)          |
| Speed                      | Slower                 | Much faster (C-optimized)     |
| Memory Efficiency          | Less                   | More                          |
| Arithmetic Operations      | ❌ No (concatenation)  | ✅ Yes (element-wise math)   |
| Multi-dimensional Support  | Limited                | Full support (2D, 3D, etc.)   |
| Broadcasting               | ❌ Not supported       | ✅ Yes                       |
| Suitable For               | General usage          | Scientific, Numeric computing |
"""
# ===============================================================================
# 📌 Example 1: Creating Lists and Arrays
# ===============================================================================

# Python List
my_list = [1, 2, 3, 4]
print("Python List:", my_list)

# NumPy Array
import numpy as np
my_array = np.array([1, 2, 3, 4])
print("NumPy Array:", my_array)

# ===============================================================================
# 📌 Example 2: Addition
# ===============================================================================

# Python List
a = [1, 2, 3]
b = [4, 5, 6]
print("List Addition:", a + b)       # ➜ Concatenation: [1, 2, 3, 4, 5, 6]

# NumPy Array
a_np = np.array([1, 2, 3])
b_np = np.array([4, 5, 6])
print("Array Addition:", a_np + b_np) # ➜ Element-wise: [5 7 9]

# ===============================================================================
# 📌 Example 3: Multiplication
# ===============================================================================

# Python List
c = [1, 2, 3]
print("List * 2:", c * 2)           # ➜ [1, 2, 3, 1, 2, 3]

# NumPy Array
c_np = np.array([1, 2, 3])
print("Array * 2:", c_np * 2)       # ➜ [2 4 6]

# ===============================================================================
# 📌 Example 4: 2D Array Support
# ===============================================================================

# Python List of Lists (2D)
matrix_list = [[1, 2], [3, 4]]
print("List 2D:", matrix_list)

# NumPy 2D Array
matrix_array = np.array([[1, 2], [3, 4]])
print("Array 2D:\n", matrix_array)

# ===============================================================================
# 📌 Example 5: Speed Comparison (Large Data)
# ===============================================================================

# Note: Try this to see the performance difference

import time

# Python List
list_data = list(range(1000000))
start = time.time()
list_result = [x * 2 for x in list_data]  # ever element multiply by 2 in that range
end = time.time()
print("List time:", end - start)

# NumPy Array
array_data = np.arange(1000000)
start = time.time()
array_result = array_data * 2
end = time.time()
print("NumPy time:", end - start)
"""
# ===============================================================================
# ✅ Summary
# ===============================================================================

🔹 Use Python List when:
    - You need to store mixed data types.
    - Performance is not critical.
    - You're working on general-purpose tasks.

🔹 Use NumPy Array when:
    - You are working with numerical data.
    - You need fast and efficient computations.
    - You want built-in support for mathematical and statistical operations.

===============================================================================
"""
#-------------------------------------------------------
# Creating Arrays:
# -----------------------------------------------------

arr = np.array([1, 2, 3])       # 1D array
arr2d = np.array([[1, 2], [3, 4]])  # 2D array

# Array Attributes:
# -----------------
arr.shape      # return the Shape of array
arr.ndim       # return the Number of dimensions   
arr.dtype      # return the Data type of elements
arr.size       # return the Total number of elements

# Array Creation Functions:
# -------------------------
np.zeros((2,3))         # 2x3 array of zeros
np.ones((3,2))          # 3x2 array of ones
np.eye(3)               # 3x3 Identity matrix
np.arange(0, 10, 2)     # [0 2 4 6 8]           ###   (start, stop, step)
np.linspace(0, 1, 5)    # 5 evenly spaced values from 0 to 1   ### (start, stop, no. of values)
np.random.rand(2,2)     # 2x2 array with random floats [0,1)
np.logspace(1,3,3)      #logarithmic scale array -> 10^1 to 10^3..... 3 points
    # np.logspace ( start ->powers,  ending->powers,  3-> no.of points)
np.full(10,2)           # output: ([2,2,2,2,2,2,2,2,2,2])   ###  np.full([row, column], element)
np.empty([2,3])         # uninitialise array -> creat array od given dimenshion without any value


"""
===============================================================================
📐 NumPy Dimensions and Shape - Explained with Examples
===============================================================================

🔹 Dimension (`ndim`):
    - Tells how many axes or levels the array has (1D, 2D, 3D, etc.).
    - Accessed with `.ndim`.

🔹 Shape (`shape`):
    - Tells the size (number of elements) along each axis.
    - Shape is returned as a tuple: (rows, columns, ...)
    - Accessed with `.shape`.
"""
# ===============================================================================
# 📌 Examples: Array Dimensions and Shape
# ===============================================================================


# 🟩 1D Array (Vector)
arr1d = np.array([10, 20, 30])      # One-dimensional array
print("1D Array:", arr1d)
print("arr1d.ndim =", arr1d.ndim)   # ➜ 1 (1D)   # here 'ndim' is no.of dimenshion
print("arr1d.shape =", arr1d.shape) # ➜ (3,) → 3 elements in 1D

# 🟨 2D Array (Matrix)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])  # 2D: 2 rows, 3 columns
print("\n2D Array:\n", arr2d)
print("arr2d.ndim =", arr2d.ndim)        # ➜ 2
print("arr2d.shape =", arr2d.shape)      # ➜ (2, 3)

# 🟦 3D Array (Tensor)
"""
A 3D array is an array of 2D arrays (i.e., a matrix of matrices).
Think of it as a cube - it has:
    - Depth (number of 2D matrices)
    - Rows (number of rows in each 2D matrix)
    - Columns (number of columns in each 2D matrix)

Shape of a 3D array is represented as: (depth, rows, columns)

Example:
    A 3D array of shape (2, 3, 4) means:
        - 2 matrices (depth)
        - Each matrix has 3 rows
        - Each row has 4 columns
"""
arr3d = np.array([[[1, 2],[3, 4]],[[5, 6],[7, 8]]])  # 3D: 2 blocks, 2 rows, 2 cols
print("\n3D Array:\n", arr3d)
print("arr3d.ndim =", arr3d.ndim)        # ➜ 3
print("arr3d.shape =", arr3d.shape)      # ➜ (2, 2, 2)

"""
=================================================================================
📘 NUMPY ARRAY ATTRIBUTES - FULL EXPLANATION FOR BEGINNERS
=================================================================================

NumPy arrays (`ndarray` objects) have many useful attributes that give you information
about their structure, memory usage, dimensions, shape, data type, etc.

These are NOT methods (you don't use parentheses), they are **properties**.

🎯 Key Attributes:
    - .ndim        → Number of dimensions (axes)
    - .shape       → Tuple of array dimensions
    - .size        → Total number of elements
    - .dtype       → Data type of elements
    - .itemsize    → Size (in bytes) of one element
    - .nbytes      → Total memory consumed (in bytes)
    - .T           → Transpose of array
    - .data        → Buffer containing actual elements (rarely used directly)
"""

import numpy as np

# 🛠️ Create a sample array
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
], dtype=np.int32)

# 🔍 .ndim → Number of dimensions (axes)
print("Number of Dimensions:", arr.ndim)  # Output: 2

# 🔍 .shape → Shape of array (rows, columns)
print("Shape of Array:", arr.shape)       # Output: (2, 3)

# 🔍 .size → Total number of elements
print("Total Elements:", arr.size)        # Output: 6

# 🔍 .dtype → Data type of each element
print("Data Type:", arr.dtype)            # Output: int32

# 🔍 .itemsize → Size (in bytes) of one element
print("Item Size (in bytes):", arr.itemsize)  # Output: 4 (int32 = 4 bytes)

# 🔍 .nbytes → Total bytes consumed by array
print("Total Bytes Used:", arr.nbytes)        # Output: 24 (6 elements × 4 bytes)

# 🔍 .T → Transpose of array (swap rows and columns)
print("Transpose:\n", arr.T)             # Output: [[1 4] [2 5] [3 6]]

# 🔍 .data → Memory buffer (advanced use)
print("Memory Buffer:", arr.data)

# Create a 2D array and swap its axes (transpose)
swapped = np.swapaxes(arr, 0, 1)  # Swaps rows and columns → same as arr.T
print(swapped)  # Output: [[1 4] [2 5] [3 6]]

"""
===============================================================================
📘 NUMPY ARRAY MANIPULATION: reshape(), ravel(), and flatten()
===============================================================================

These functions are used to change the shape or layout of NumPy arrays,
but they work in slightly different ways and use cases.

------------------------------------------------------------------------------
🔸 1. reshape(new_shape)
------------------------------------------------------------------------------
🔹 Used to give a new shape to an array **without changing the data**.
🔹 Returns a **view** (if possible) — doesn't copy data.
🔹 The total number of elements must remain the same.

📌 Syntax:
    new_array = arr.reshape(rows, cols)
    new_array = arr.reshape(-1, cols)  # -1 lets NumPy calculate automatically

"""

import numpy as np

# Original array with 6 elements
arr = np.array([1, 2, 3, 4, 5, 6])

# Reshape into 2 rows and 3 columns
reshaped = arr.reshape(2, 3)

print("Original Array:", arr)
print("Reshaped (2x3):\n", reshaped)

"""
------------------------------------------------------------------------------
🔸 2. ravel()
------------------------------------------------------------------------------
🔹 Flattens the array to 1D (row-wise) — returns a **view** (if possible).
🔹 Very memory efficient as it avoids copying.

📌 Syntax:
    flat_array = arr.ravel()
"""

raveled = reshaped.ravel()
print("Raveled (1D view):", raveled)

"""
------------------------------------------------------------------------------
🔸 3. flatten()
------------------------------------------------------------------------------
🔹 Also flattens to 1D, but always returns a **copy** of the data.
🔹 Safer if you want to make changes to the flattened version.
🔹 both convert  to 1-D array but when we use ravel method we return view of original array
    but we use flattenn  we creat a new array

📌 Syntax:
    flat_array = arr.flatten()
"""

flattened = reshaped.flatten()
print("Flattened (1D copy):", flattened)

"""
===============================================================================
🧠 SUMMARY COMPARISON:
===============================================================================
| Function   | Output Shape | Returns View or Copy | Modifies Original? |
|------------|---------------|----------------------|---------------------|
| reshape()  | Custom shape  | View (if possible)   | No                  |
| ravel()    | 1D array      | View (if possible)   | No                  |
| flatten()  | 1D array      | Copy                 | No                  |
===============================================================================

✅ reshape(): Change shape (must have same total elements)
✅ ravel(): Flatten into 1D (returns view)
✅ flatten(): Flatten into 1D (returns copy, safer for editing)

"""

# ✅ Let’s check if flatten is a copy or not
flattened[0] = 100
print("Flattened changed:", flattened)
print("Reshaped unchanged:\n", reshaped)  # reshaped array not affected

# ✅ Let’s check if ravel is a view
raveled[0] = 999
print("Raveled changed:", raveled)
print("Reshaped changed too:\n", reshaped)  # reshaped array is affected


"""
================================================================================
🧬 NumPy Data Types and Type Casting (Beginner to Intermediate)
================================================================================

🔹 NumPy is designed for numerical computations and supports a variety of **data types**.

🧠 Key NumPy Data Types:
-------------------------
    int8, int16, int32, int64      → Signed integers (8, 16, 32, 64 bits)
    uint8, uint16, uint32, uint64  → Unsigned integers (positive only)
    float16, float32, float64      → Floating point numbers
    complex64, complex128          → Complex numbers
    bool                           → Boolean (True/False)
    object                         → Python objects
    str                            → Strings

You can specify the `dtype` when creating an array.

Example:
    np.array([1, 2, 3], dtype=np.float32)
"""

import numpy as np

# 🎯 Example: Creating arrays with different data types
arr_int = np.array([1, 2, 3], dtype=np.int32)
arr_float = np.array([1.5, 2.6, 3.7], dtype=np.float64)
arr_bool = np.array([0, 1, 2, 3], dtype=bool)  # Non-zero becomes True

print("Integer Array:", arr_int)
print("Float Array:", arr_float)
print("Boolean Array:", arr_bool)

# 🔍 Checking the data type of an array
print("Data Type of arr_int:", arr_int.dtype)
print("Data Type of arr_float:", arr_float.dtype)
print("Data Type of arr_bool:", arr_bool.dtype)

"""
================================================================================
🔄 Type Casting (Changing Data Type of Array)
================================================================================

You can change the data type of a NumPy array using:
    🔸 .astype(new_type)
    🔸 np.astype(type) returns a new array, original is unchanged
"""

# ✅ Example 1: Float to Integer
arr_cast = arr_float.astype(np.int32)
print("Float to Integer:", arr_cast)

# ✅ Example 2: Integer to Boolean
arr_bool_cast = arr_int.astype(bool)
print("Integer to Boolean:", arr_bool_cast)

# ✅ Example 3: Integer to String
arr_str = arr_int.astype(str)
print("Integer to String:", arr_str)

# 🧠 Important Note:
"""
- Casting float to int truncates the decimal part (not rounding).
- Casting string to int/float is possible only if all elements are valid numbers.
"""

# ❌ Example: Invalid cast from non-numeric string to int
try:
    np.array(["one", "two", "three"]).astype(int)
except Exception as e:
    print("Casting Error:", e)


"""
===============================================================================
🧠 ASSIGNMENT OPERATOR (=) IN PYTHON & NUMPY
===============================================================================

The assignment operator `=` is used to assign a **reference** of one variable
or object to another — **not a copy** unless explicitly told.

In NumPy, this behavior is very important because modifying one array 
may unintentionally modify another if they share the same data.

-------------------------------------------------------------------------------
🔹 Basic Python Example
-------------------------------------------------------------------------------
"""

# ✅ Basic Python assignment
a = 5
b = a   # b gets the value of a
b = 10  # changing b doesn’t affect a

print("a:", a)  # Output: 5
print("b:", b)  # Output: 10

"""
🧠 Note: In simple data types (int, float, str), assignment creates a **copy**
         because these are **immutable** in Python.
"""

# ---------------------------------------------------------------------------
# 🔸 Now let’s see how assignment works in NumPy (with mutable data)
# ---------------------------------------------------------------------------

import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = arr1      # Using assignment operator (=)

arr2[0] = 100     # Modify arr2

print("arr1:", arr1)  # arr1 is also affected ➜ [100   2   3]
print("arr2:", arr2)  # arr2 ➜ [100   2   3]

"""
📌 KEY POINT:
    arr2 = arr1  → Does **not** create a new array
                  Both arr1 and arr2 point to the same data in memory

🧠 This is called: SHALLOW COPY (only references copied)
"""

# ---------------------------------------------------------------------------
# 🔸 How to Create a COPY (deep copy)
# ---------------------------------------------------------------------------

arr3 = arr1.copy()   # 🔁 Creates a deep copy

arr3[1] = 999
print("arr1 (original):", arr1)  # ➜ Unchanged
print("arr3 (copy):", arr3)      # ➜ Modified

"""
📌 copy(): Creates a completely independent copy of the array.
📌 Use copy() when you want to preserve the original data.

===============================================================================
📋 SUMMARY TABLE
===============================================================================

| Operation      | Type         | Description                              |
|----------------|--------------|------------------------------------------|
| arr2 = arr1    | Shallow Copy | Both point to the same memory            |
| arr2 = arr1.copy() | Deep Copy | arr2 is independent of arr1             |

Always be careful when using `=` with NumPy arrays, especially in data science
and ML projects — accidental shallow copies can introduce bugs.

===============================================================================
"""

"""
===============================================================================
📘 Concept : View vs Copy in Python Lists & NumPy
===============================================================================

🔹 In Python lists:
    - Slicing always creates a **copy**, not a view.
    - Changes to the slice do NOT affect the original list.

Example:
"""

b = [10, 20, 30, 40, 50]
slice_copy = b[1:4]      # → [20, 30, 40]
slice_copy[0] = 99       # Modifying the slice

print("Original List b: ", b)            # [10, 20, 30, 40, 50]
print("Modified Slice : ", slice_copy)   # [99, 30, 40]

"""
🔹 In NumPy arrays:
    - Slicing creates a **view** (not a copy by default).
    - Changes to the slice **affect** the original array!

Example:
"""

import numpy as np

arr = np.array([10, 20, 30, 40, 50])
view = arr[1:4]
view[0] = 999   # Modifying the view

print("Original NumPy arr: ", arr)     # [10 999 30 40 50]
print("View (slice):       ", view)    # [999  30  40]

"""
📌 To create a true copy in NumPy:
    use `.copy()` method

    copy_arr = arr[1:4].copy()
"""
# ✅ Quick Tip:
# You can check if two arrays share the same data:
print(np.shares_memory(arr1, arr2))  # ➜ True
print(np.shares_memory(arr1, arr3))  # ➜ False


"""
===============================================================================
🧮 NUMPY ARITHMETIC OPERATIONS
===============================================================================

NumPy supports **element-wise** arithmetic operations on arrays — just like
how you'd operate on individual numbers. These operations are **vectorized**, 
which makes NumPy much faster than regular Python loops.

------------------------------------------------------------------------------
🔹 Supported Arithmetic Operations
------------------------------------------------------------------------------
| Operation | Operator | Function Equivalent |
|-----------|----------|----------------------|
| Add       | +        | np.add()             |
| Subtract  | -        | np.subtract()        |
| Multiply  | *        | np.multiply()        |
| Divide    | /        | np.divide()          |
| Floor Div | //       | np.floor_divide()    |
| Modulus   | %        | np.mod()             |
| Power     | **       | np.power()           |
"""

import numpy as np

# Sample arrays
arr1 = np.array([10, 20, 30])
arr2 = np.array([1, 2, 3])

# ---------------------- Basic Arithmetic ----------------------
add_result = arr1 + arr2        # ➜ [11 22 33]
sub_result = arr1 - arr2        # ➜ [ 9 18 27]
mul_result = arr1 * arr2        # ➜ [10 40 90]
div_result = arr1 / arr2        # ➜ [10. 10. 10.]   # float value return
results = arr1 @ arr2                           # 1*10 + 2*20 + 3*30 = 140 (dot product)
# ---------------------- Floor Division ------------------------
floor_div = arr1 // arr2        # ➜ [10 10 10]    # intiger return

# ---------------------- Modulus -------------------------------
mod_result = arr1 % arr2        # ➜ [0 0 0]  # reminder

# ---------------------- Power ---------------------------------
power_result = arr1 ** arr2     # ➜ [10^1, 20^2, 30^3] = [10 400 27000]

# Print all results
print("Addition:", add_result)
print("Subtraction:", sub_result)
print("Multiplication:", mul_result)
print("Division:", div_result)
print("Floor Division:", floor_div)
print("Modulus:", mod_result)
print("Power:", power_result)

"""
===============================================================================
🧠 IMPORTANT RULES
===============================================================================

1️⃣ Operations are **element-wise**:
    - Both arrays must be of same shape or broadcastable.

2️⃣ Scalar operations:
    - You can also operate an array with a number (broadcasting):
"""

scalar_result = arr1 + 5      # ➜ [15 25 35]
print("Scalar Addition:", scalar_result)

"""
3️⃣ Broadcasting:
    - If shapes are different, NumPy tries to automatically adjust smaller
      dimensions to match the larger one.
"""

arr3 = np.array([[1], [2], [3]])     # Shape (3,1)
arr4 = np.array([10, 20, 30])        # Shape (3,) ➜ broadcast to (1,3)
broadcast_result = arr3 * arr4
print("Broadcasting Result:\n", broadcast_result)


"""
===============================================================================
🔢 NUMPY UNIVERSAL FUNCTIONS (UFUNCS)
===============================================================================

📌 What are UFUNCS?

- Universal functions (ufuncs) are **vectorized functions** provided by NumPy
  that operate **element-wise** on `ndarray` objects.

- They are **highly optimized** C-implemented functions and work much faster
  than Python loops.

- They support:
    ✅ Element-wise operations
    ✅ Broadcasting
    ✅ Type casting
    ✅ Optional output arrays

-------------------------------------------------------------------------------
🔹 EXAMPLES OF UFUNCS
-------------------------------------------------------------------------------
| Category         | Examples                                 |
|------------------|------------------------------------------|
| Arithmetic       | add, subtract, multiply, divide, power   |
| Trigonometric    | sin, cos, tan, arcsin, arccos, arctan    |
| Exponential/Log  | exp, log, log2, log10                    |
| Rounding         | around, floor, ceil, trunc               |
| Comparison       | greater, less, equal, not_equal          |
| Aggregate        | sum, min, max, mean, std, var, prod      |

"""
import numpy as np

arr = np.array([1, 4, 9, 16, 25])

# ---------------------- √ Square Root ----------------------
sqrt_arr = np.sqrt(arr)          # ➜ [1. 2. 3. 4. 5.]
print("Square Roots:", sqrt_arr)

# ---------------------- ^ Power ----------------------------
squared = np.power(arr, 2)       # ➜ arr^2
print("Squared Values:", squared)

# ---------------------- Logarithm --------------------------
log_vals = np.log(arr)           # ➜ natural log
print("Logarithm:", log_vals)

# ---------------------- Exponential ------------------------
exp_vals = np.exp([1, 2, 3])     # ➜ e^1, e^2, e^3
print("Exponential:", exp_vals)

# ---------------------- Trigonometry -----------------------
angles = np.array([0, np.pi/2, np.pi])
sin_values = np.sin(angles)       # ➜ [0, 1, 0]
print("Sine:", sin_values)

# ---------------------- Rounding ---------------------------
decimal_arr = np.array([1.123, 2.567, 3.987])
rounded = np.round(decimal_arr, 2)  # Round to 2 decimal places
print("Rounded:", rounded)

"""
===============================================================================
📌 ADVANTAGE OF UFUNCS OVER LOOPS:
===============================================================================
✅ Faster execution
✅ Cleaner and shorter syntax
✅ Works with broadcasting and multi-dimensional arrays

# Python Loop (Slow)
result = []
for x in arr:
    result.append(x ** 0.5)

# NumPy (Fast)
result = np.sqrt(arr)

===============================================================================
🧠 UFUNC ATTRIBUTES & METHODS
===============================================================================

All ufuncs are objects of type `numpy.ufunc` and support methods like:

- .reduce(): Applies function cumulatively to reduce array
- .accumulate(): Applies function cumulatively and keeps intermediate results
- .outer(): Performs outer product
- .at(): In-place operation on specified index

"""

# Example of ufunc method: reduce
arr = np.array([1, 2, 3, 4])
sum_result = np.add.reduce(arr)         # ➜ 10
prod_result = np.multiply.reduce(arr)   # ➜ 24

print("Sum using reduce():", sum_result)
print("Product using reduce():", prod_result)


"""
===============================================================================
🔍 INDEXING AND SLICING IN NUMPY ARRAYS
===============================================================================

📌 What is Indexing?
- Indexing is used to access specific elements in a NumPy array.
- Works similarly to Python lists but supports **multi-dimensional** access.

📌 What is Slicing?
- Slicing is used to access a **range or subset** of elements in an array.
- Follows the format: `array[start:stop:step]`

"""

import numpy as np

# ---------------------- 1D ARRAY INDEXING ----------------------
arr1D = np.array([10, 20, 30, 40, 50])

# ✅ Indexing (Positive)
first_elem = arr1D[0]     # ➜ 10
last_elem = arr1D[-1]     # ➜ 50

# ✅ Slicing
slice1 = arr1D[1:4]       # ➜ [20, 30, 40]
slice2 = arr1D[:3]        # ➜ [10, 20, 30]
slice3 = arr1D[::2]       # ➜ [10, 30, 50] (every second element)

print("1D Indexing:", first_elem, last_elem)
print("1D Slicing:", slice1, slice2, slice3)

# ---------------------- 2D ARRAY INDEXING ----------------------
arr2D = np.array([[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]])

# ✅ Indexing Rows and Elements
elem = arr2D[1, 2]          # ➜ 6 (row 1, column 2)
row1 = arr2D[1]             # ➜ [4, 5, 6] (entire 2nd row)
col1 = arr2D[:, 1]          # ➜ [2, 5, 8] (entire 2nd column)

# ✅ Slicing
sub_matrix = arr2D[0:2, 1:3]  # ➜ [[2, 3], [5, 6]]
        #    arr2D[0:2, 1:3] selects:
        #    Rows:    row 0 and row 1
        #    Columns: column 1 and column 2


print("2D Indexing & Slicing:")
print("Element at [1,2]:", elem)
print("Second row:", row1)
print("Second column:", col1)
print("Sub-matrix:\n", sub_matrix)

# ---------------------- ADVANCED INDEXING ----------------------
"""
You can use:
  ✅ Boolean indexing
  ✅ Integer array indexing
"""

# Boolean Indexing
bool_idx = arr1D > 30         # ➜ [False, False, False, True, True]
filtered = arr1D[bool_idx]    # ➜ [40, 50]

# Or directly:
filtered2 = arr1D[arr1D > 30] # ➜ [40, 50]

# Integer Indexing
arr = np.array([10, 20, 30, 40, 50])
index = [0, 2, 4]
picked = arr[index]           # ➜ [10, 30, 50]

print("Boolean Indexed:", filtered2)
print("Picked via Integer Indexing:", picked)

# ---------------------- 3D ARRAY INDEXING ----------------------
arr3D = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

# Shape: (2, 2, 2)
val = arr3D[1, 1, 0]         # ➜ 7 (block 1, row 1, col 0)

print("3D Accessed Value:", val)

"""
===============================================================================
📋 QUICK REFERENCE:
===============================================================================
✅ 1D Index:         arr[i]
✅ 2D Index:         arr[i, j] or arr[i][j]
✅ 3D Index:         arr[i, j, k]
✅ Slicing:          arr[start:stop:step]
✅ Row:              arr[i, :]
✅ Column:           arr[:, j]
✅ Sub-matrix:       arr[1:3, 0:2]
✅ Boolean Filter:   arr[arr > 10]
✅ Fancy Indexing:   arr[[0, 2, 4]]

===============================================================================
"""

"""
===============================================================================
📘 TOPIC: LOOPING in NumPy Arrays
===============================================================================

✅ You can loop over NumPy arrays using regular `for` loops,
   just like Python lists. But NumPy also supports powerful
   alternatives like vectorized operations for efficiency.

──────────────────────────────────────────────────────────
🔹 1D ARRAY LOOPING
──────────────────────────────────────────────────────────
"""

import numpy as np

arr1D = np.array([10, 20, 30, 40, 50])

# Traditional Python-style loop
for val in arr1D:
    print("Element:", val)

"""
OUTPUT:
Element: 10
Element: 20
Element: 30
Element: 40
Element: 50
"""

"""
──────────────────────────────────────────────────────────
🔹 2D ARRAY LOOPING (Row-wise)
──────────────────────────────────────────────────────────
"""

arr2D = np.array([[1, 2, 3],
                  [4, 5, 6]])

# Loop over rows
for row in arr2D:
    print("Row:", row)

"""
OUTPUT:
Row: [1 2 3]
Row: [4 5 6]
"""

"""
──────────────────────────────────────────────────────────
🔹 NESTED LOOPING (Element-wise)
──────────────────────────────────────────────────────────
"""

# Loop over each element in 2D array
for row in arr2D:
    for item in row:
        print("Item:", item)

"""
OUTPUT:
Item: 1
Item: 2
Item: 3
Item: 4
Item: 5
Item: 6
"""

"""
──────────────────────────────────────────────────────────
🔹 LOOPING with np.nditer() (Flexible & Efficient)
──────────────────────────────────────────────────────────

📌 `np.nditer()` allows looping over **multi-dimensional arrays**
    as if they are flat - element-by-element.
"""

# Element-wise loop using nditer
for x in np.nditer(arr2D):
    print("Iterated Item:", x)

"""
OUTPUT:
Iterated Item: 1
Iterated Item: 2
Iterated Item: 3
Iterated Item: 4
Iterated Item: 5
Iterated Item: 6
"""

"""
──────────────────────────────────────────────────────────
🔹 Bonus: Loop with Index - use np.ndenumerate()
──────────────────────────────────────────────────────────
"""

for idx, x in np.ndenumerate(arr2D):
    print("Index:", idx, "→ Value:", x)

"""
OUTPUT:
Index: (0, 0) → Value: 1
Index: (0, 1) → Value: 2
Index: (0, 2) → Value: 3
Index: (1, 0) → Value: 4
Index: (1, 1) → Value: 5
Index: (1, 2) → Value: 6
"""

"""
===============================================================================
⚡ NOTE on PERFORMANCE:
===============================================================================
✔️ Loops in NumPy are slower than vectorized operations.
✔️ Always try to use NumPy functions (like np.sum, np.mean, etc.)
   instead of manual loops when possible for speed and clarity.
"""


"""
===============================================================================
📘 TOPIC: CONCATENATION vs STACKING in NumPy
===============================================================================
Both are used to join arrays, but with different purposes and syntax.

──────────────────────────────────────────────────────────
🔹 CONCATENATION — Using np.concatenate()
──────────────────────────────────────────────────────────
✔️ Joins two or more arrays along an existing axis.
"""

import numpy as np

# Concatenating 1D arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
result1 = np.concatenate((a, b))
print("1D Concatenation:", result1)  # Output: [1 2 3 4 5 6]

# Concatenating 2D arrays along axis 0 (row-wise)
x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6]])
result2 = np.concatenate((x, y), axis=0)
print("2D Concatenation (axis=0):\n", result2)

# Concatenating 2D arrays along axis 1 (column-wise)
z = np.array([[7], [8]])
result3 = np.concatenate((x, z), axis=1)
print("2D Concatenation (axis=1):\n", result3)

"""
──────────────────────────────────────────────────────────
🔹 STACKING — Using np.stack(), np.vstack(), np.hstack()
──────────────────────────────────────────────────────────
✔️ Joins arrays **along a new axis**
"""

# Using np.stack() → Adds a new axis
stacked = np.stack((a, b), axis=0)  # New axis → shape (2, 3)
print("Stacked (axis=0):\n", stacked)

stacked2 = np.stack((a, b), axis=1)  # Shape (3, 2)
print("Stacked (axis=1):\n", stacked2)

"""
──────────────────────────────────────────────────────────
🔹 VERTICAL STACKING — np.vstack()
──────────────────────────────────────────────────────────
✔️ Stacks arrays row-wise (as new rows)
"""

vstacked = np.vstack((a, b))
print("Vertical Stack:\n", vstacked)
# Output:
# [[1 2 3]
#  [4 5 6]]

"""
──────────────────────────────────────────────────────────
🔹 HORIZONTAL STACKING — np.hstack()
──────────────────────────────────────────────────────────
✔️ Stacks arrays column-wise (as new columns)
"""

hstacked = np.hstack((a, b))
print("Horizontal Stack:", hstacked)  # Output: [1 2 3 4 5 6]


"""
📘 NUMPY: SPLITTING ARRAYS
──────────────────────────────────────────
🔹 Splitting means dividing an array into multiple sub-arrays.
🔹 Useful when processing data in chunks.
🔹 Types of splitting:
    1. np.split()
    2. np.array_split()
    3. np.hsplit() → Horizontal (columns)
    4. np.vsplit() → Vertical (rows)
    5. np.dsplit() → Depth-wise for 3D arrays
──────────────────────────────────────────
"""

import numpy as np

# Create a 1D array of 9 elements
arr = np.arange(1, 10)  # [1 2 3 4 5 6 7 8 9]

# 🔹 1. np.split(array, sections) → Equal-sized parts
equal_split = np.split(arr, 3)  
# ➤ [[1 2 3], [4 5 6], [7 8 9]]

# 🔹 2. np.array_split(array, sections) → Unequal splits allowed
unequal_split = np.array_split(arr, 4)  
# ➤ [[1 2 3], [4 5], [6 7], [8 9]]

# 🔹 3. Splitting 2D Arrays
arr2D = np.arange(1, 10).reshape(3, 3)
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]

# Horizontal split (split columns)
h_split = np.hsplit(arr2D, 3)  
# ➤ [ [1], [2], [3] (column-wise split) ]

# Vertical split (split rows)
v_split = np.vsplit(arr2D, 3)  
# ➤ [ [1 2 3], [4 5 6], [7 8 9] (row-wise split) ]

# 🔹 4. Depth Split (Only for 3D arrays)
arr3D = np.arange(27).reshape(3, 3, 3)
d_split = np.dsplit(arr3D, 3)  
# ➤ Splits along 3rd axis (depth)

"""
🧠 QUICK NOTES:
- Use np.split() when you want equal chunks → will raise error if not divisible.
- Use np.array_split() for flexibility → uneven splits allowed.
- hsplit / vsplit → Only for 2D and higher arrays.
- dsplit → Used for 3D arrays and splits along axis=2.
──────────────────────────────────────────
"""

# =================================================================

"""
📘 NUMPY: REPEAT vs TILE
──────────────────────────────────────────── 
🔹 Both functions are used to replicate elements in arrays,
   but they work differently.

🔸 np.repeat(array, repeats)
    → Repeats each element in the array.
    → Works element-wise.

🔸 np.tile(array, reps)
    → Repeats the whole array as a block.
    → Works array-wise.
────────────────────────────────────────────
"""

import numpy as np

# Create a simple array
a = np.array([1, 2, 3])

# 🔹 np.repeat → Repeats each element the specified number of times
repeat_result = np.repeat(a, 2)
# ➤ Output: [1 1 2 2 3 3]
# Each element is repeated 2 times.

# You can also pass a list of repeat counts
repeat_custom = np.repeat(a, [1, 2, 3])
# ➤ Output: [1 2 2 3 3 3]
# 1 is repeated 1x, 2 is repeated 2x, 3 is repeated 3x.

# 🔹 np.tile → Repeats the whole array a number of times
tile_result = np.tile(a, 2)
# ➤ Output: [1 2 3 1 2 3]
# The entire array is repeated 2 times in sequence.

# Tiling with shape
tile_matrix = np.tile(a, (2, 3))
# ➤ Output:
# [[1 2 3 1 2 3]
#  [1 2 3 1 2 3]]
# Array is repeated to form a matrix of shape (2, 6)

"""
🧠 KEY DIFFERENCE SUMMARY:
────────────────────────────────────────────
np.repeat:        [1 2 3] → [1 1 2 2 3 3]
np.tile:          [1 2 3] → [1 2 3 1 2 3]

repeat → element-wise replication
tile   → whole array replication

repeat([1,2,3], [1,2,3]) → custom per-element repeat
tile([1,2,3], (rows, cols)) → shape-wise tiling
────────────────────────────────────────────
"""

# ====================================================================

"""
📘 NUMPY: AGGREGATE FUNCTIONS, CONDITIONAL OPERATIONS & MASKING
────────────────────────────────────────────────────────────────────
🔹 Aggregate functions = Operations that reduce array to a single value/stat
🔹 Conditional operations = Applying conditions on arrays element-wise
🔹 Masking = Creating boolean masks to filter or modify data
────────────────────────────────────────────────────────────────────
"""

import numpy as np

# Sample array
arr = np.array([[1, 2, 3], [4, 5, 6]])

# ──────────────────────────────────────
# 📌 1. AGGREGATE FUNCTIONS

# Total sum of all elements
np.sum(arr)            # ➤ 21

# Sum along rows (axis=1)
np.sum(arr, axis=1)    # ➤ [6, 15]

# Minimum and Maximum
np.min(arr)            # ➤ 1
np.max(arr)            # ➤ 6

# Mean and Median
np.mean(arr)           # ➤ 3.5
np.median(arr)         # ➤ 3.5

# Standard deviation and Variance
np.std(arr)            # ➤ 1.7078
np.var(arr)            # ➤ 2.9166

# Cumulative sum
np.cumsum(arr)         # ➤ [1 3 6 10 15 21]

# Cumulative product
np.cumprod(arr)        # ➤ [1 2 6 24 120 720]

# ──────────────────────────────────────
# 📌 2. CONDITIONAL OPERATIONS

# Basic element-wise comparison
greater_than_3 = arr > 3
# ➤ [[False False False]
#     [ True  True  True]]

equal_to_2 = arr == 2
# ➤ [[False  True False]
#     [False False False]]

# Conditional selection using boolean indexing
arr[arr > 3]     # ➤ [4 5 6]

# Set all values greater than 3 to 99
modified_arr = arr.copy()
modified_arr[modified_arr > 3] = 99
# ➤ [[1 2 3]
#     [99 99 99]]

# ──────────────────────────────────────
# 📌 3. MASKING IN NUMPY

# Mask: a boolean array used to filter values
mask = arr % 2 == 0     # Even numbers mask
# ➤ [[False  True False]
#     [ True False  True]]

# Using mask to extract values
even_values = arr[mask]
# ➤ [2 4 6]

# Using mask to modify values
arr_masked = arr.copy()
arr_masked[mask] = -1
# ➤ [[ 1 -1  3]
#     [-1  5 -1]]

# ──────────────────────────────────────
# 📌 BONUS: np.where()

# If element > 3, keep it, else set to 0
np.where(arr > 3, arr, 0)
# ➤ [[0 0 0]
#     [4 5 6]]

"""
🧠 QUICK RECAP:
─────────────────────────────────────
Aggregate Functions:
    ➤ sum, mean, median, std, var, min, max, cumsum, cumprod

Conditional Operations:
    ➤ Use >, <, ==, != etc. element-wise
    ➤ Works with boolean indexing

Masking:
    ➤ Create boolean masks for filtering or changing values
    ➤ Powerful tool for data cleaning and transformation
─────────────────────────────────────
"""

# =========================================================================================

"""
📘 NUMPY: VECTORIZATION & BROADCASTING
─────────────────────────────────────────────────────────────
🔹 Vectorization = Performing operations directly on entire arrays 
                   without using explicit loops.
🔹 Broadcasting  = NumPy's ability to perform arithmetic operations 
                   on arrays of different shapes.

✨ These features make NumPy fast and memory-efficient.
─────────────────────────────────────────────────────────────
"""

import numpy as np

# ────────────────────────────────────────
# 📌 1. VECTORIZATION

# Without vectorization (Python loop)
a = [1, 2, 3, 4]
result_loop = [x * 2 for x in a]     # ➤ [2, 4, 6, 8]

# With vectorization (NumPy array)
arr = np.array([1, 2, 3, 4])
result_vector = arr * 2              # ➤ [2 4 6 8]

# 🔸 Faster, cleaner, and more memory efficient.

# Vectorized element-wise operations
arr_squared = arr ** 2               # ➤ [1 4 9 16]
arr_plus_one = arr + 1              # ➤ [2 3 4 5]
arr_log = np.log(arr)               # ➤ [0.0 0.69 1.09 1.38]

"""
🧠 Vectorization Summary:
    ➤ Avoids for-loops
    ➤ Enables faster matrix operations
    ➤ Cleaner syntax and better performance
"""

# ────────────────────────────────────────
# 📌 2. BROADCASTING

"""
Broadcasting Rules:
────────────────────────────────
If two arrays differ in shape, NumPy stretches the smaller one 
so element-wise operations are still possible, *without copying data*.

➤ Broadcasting works when:
   - Dimensions are equal, or
   - One of them is 1
────────────────────────────────
"""

# Example 1: Add scalar to array
arr = np.array([1, 2, 3])
broadcasted_sum = arr + 10
# ➤ [11 12 13]  ← 10 gets broadcast to each element

# Example 2: Add 1D array to 2D array
matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])
row = np.array([10, 20, 30])
result = matrix + row
# ➤ [[11 22 33]
#     [14 25 36]]
# Row vector is broadcast to both rows

# Example 3: Column vector to matrix
col = np.array([[10], [20]])    # shape (2,1)
result2 = matrix + col
# ➤ [[11 12 13]
#     [24 25 26]]

# Example 4: Incompatible shapes (raises error)
# a = np.array([[1, 2], [3, 4]])
# b = np.array([1, 2, 3])
# a + b  # ❌ Error: shapes not broadcastable

"""
🧠 Broadcasting Summary:
    ➤ NumPy "stretches" arrays to match dimensions
    ➤ Works without copying large data
    ➤ Speeds up element-wise operations across mismatched shapes
"""

# =============================================================================================

"""
📘 NUMPY: HANDLING MISSING VALUES (NaN)
─────────────────────────────────────────────────────────────
🔹 NaN stands for "Not a Number" — represents missing or undefined data.
🔹 NumPy uses `np.nan` to denote missing values (float only).
🔹 Operations with NaN usually result in NaN — unless explicitly handled.
─────────────────────────────────────────────────────────────
"""

import numpy as np

# ──────────────────────────────────────
# 📌 1. CREATING ARRAYS WITH NaN VALUES

data = np.array([1, 2, np.nan, 4, 5])
# ➤ [ 1.  2. nan  4.  5.]

# Check where values are NaN
np.isnan(data)
# ➤ [False False  True False False]

# ──────────────────────────────────────
# 📌 2. OPERATIONS WITH NaN

# Sum, mean, etc., will return NaN if any NaN exists
np.sum(data)     # ➤ nan
np.mean(data)    # ➤ nan

# Use nan-safe versions to ignore NaN values
np.nansum(data)     # ➤ 12.0
np.nanmean(data)    # ➤ 3.0
np.nanmin(data)     # ➤ 1.0
np.nanmax(data)     # ➤ 5.0
np.nanstd(data)     # ➤ 1.8257

"""
✅ Use np.nan<function> versions for:
    ➤ sum, mean, min, max, std, var
"""

# ──────────────────────────────────────
# 📌 3. REMOVING OR REPLACING NaN VALUES

# Remove NaN values from the array
clean_data = data[~np.isnan(data)]
# ➤ [1. 2. 4. 5.]

# Replace NaN with a specific value (like 0 or mean)
data_filled = np.where(np.isnan(data), 0, data)
# ➤ [1. 2. 0. 4. 5.]

# Replace NaN with column mean
data = np.array([1.0, 2.0, np.nan, 4.0, 5.0])
mean_val = np.nanmean(data)
data[np.isnan(data)] = mean_val
# ➤ [1. 2. 3. 4. 5.]  (since mean = 3)

"""
🧠 QUICK SUMMARY: Handling NaN in NumPy
─────────────────────────────────────
1. Check NaNs using         → np.isnan()
2. Remove NaNs              → arr[~np.isnan(arr)]
3. Replace NaNs             → np.where(np.isnan(), value, arr)
4. Use nan-safe functions   → np.nansum(), np.nanmean(), etc.
─────────────────────────────────────
"""

# ✅ END OF MISSING VALUE HANDLING

# Useful Array Methods:
# ---------------------
"""
a.sum()        # Sum of all elements
a.mean()       # Mean of elements
a.max(), a.min()
a.std()        # Standard deviation
a.sort()"""

# Advanced: Linear Algebra:
# --------------------------
from numpy.linalg import inv, eig
A = np.array([[1, 2], [3, 4]])
inv(A)                  # Matrix inverse
eig(A)                  # Eigenvalues and eigenvectors

# Advanced: Random Module:
# ------------------------
np.random.seed(42)     # For reproducibility
np.random.randint(0, 10, size=(2,3))  # Random ints
np.random.normal(loc=0, scale=1, size=(2,2))  # Normal distribution

# Saving and Loading Arrays:
# --------------------------
np.save('my_array.npy', a)       # Save to file
np.load('my_array.npy')          # Load from file

# Best Practices:
# ---------------
# - Use vectorized operations instead of loops for speed.
# - Set random seed for reproducibility.
# - Use appropriate dtype for memory optimization.

# ===============================
# This guide gives a foundational and advanced overview of NumPy.
# ===============================



# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#           ADVANCE VERSION
# **********************************************************************
import numpy as np

# -----------------------------------------------
# 🔶 Advanced Indexing & Slicing
# -----------------------------------------------

"""
Advanced Indexing and Slicing
Used for selecting parts of arrays using steps, negative indexing, and boolean masks
"""

a = np.arange(10)
# Basic slicing with steps
sliced = a[::2]  # Get every second element [0 2 4 6 8]

# Negative slicing
reversed_a = a[::-1]  # Reverse the array

# Boolean indexing
bool_idx = a[a > 5]  # Get values greater than 5 [6 7 8 9]

# Index with a list of positions
indexed = a[[1, 3, 5]]  # Get elements at positions 1, 3, and 5


# -----------------------------------------------
# 🔶 Conditional Operations
# -----------------------------------------------

"""
Conditional Operations
Used to apply logic like SQL WHERE clause on arrays
"""

arr = np.array([10, 20, 30, 40])

# np.where(condition, value_if_true, value_if_false)
result = np.where(arr > 25, arr, -1)  # Replace values ≤ 25 with -1

# np.select for multiple conditions
conditions = [arr < 15, arr < 35]
choices = [100, 200]
select_result = np.select(conditions, choices, default=0)


# -----------------------------------------------
# 🔶 Aggregate Functions
# -----------------------------------------------

"""
Aggregate Functions
Used for analytics and summarization
"""

data = np.array([[1, 2, 3], [4, 5, 6]])

# Sum of all elements
total_sum = np.sum(data)

# Mean across entire array
mean_all = np.mean(data)

# Min, Max, Std
min_val = np.min(data)
max_val = np.max(data)
std_val = np.std(data)

# Use axis to summarize rows or columns
col_sum = np.sum(data, axis=0)  # column-wise
row_sum = np.sum(data, axis=1)  # row-wise


# -----------------------------------------------
# 🔶 Stacking & Splitting Arrays
# -----------------------------------------------

"""
Stacking and Splitting
Used for merging or breaking arrays into parts
"""

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

# Vertical stacking (rows)
v_stacked = np.vstack((a, b))

# Horizontal stacking (columns)
h_stacked = np.hstack((a, b))

# Splitting arrays
arr = np.array([[1, 2, 3], [4, 5, 6]])
split_result = np.hsplit(arr, 3)  # Split into 3 columns


# -----------------------------------------------
# 🔶 Repeat vs Tile
# -----------------------------------------------

"""
Repeat vs Tile
repeat() repeats elements individually, tile() repeats whole array
"""

x = np.array([1, 2, 3])

# Repeat each element 2 times
repeated = np.repeat(x, 2)  # [1 1 2 2 3 3]

# Tile entire array 2 times
tiled = np.tile(x, 2)  # [1 2 3 1 2 3]


# -----------------------------------------------
# 🔶 Handling NaN and Inf
# -----------------------------------------------

"""
Handling NaN and Inf
Useful when working with real-world messy data
"""

dirty = np.array([1, 2, np.nan, np.inf])

# Detect NaN or Inf
nan_mask = np.isnan(dirty)
inf_mask = np.isinf(dirty)

# Use nan-safe functions
clean_mean = np.nanmean(dirty)  # Ignores NaN
clean_std = np.nanstd(dirty)


# -----------------------------------------------
# 🔶 Masked Arrays
# -----------------------------------------------

"""
Masked Arrays
Hide specific invalid/missing entries from computation
"""

masked_arr = np.ma.array([1, 2, 999, 3], mask=[0, 0, 1, 0])  # 999 is masked
masked_mean = masked_arr.mean()  # Ignores 999 in computation


# -----------------------------------------------
# 🔶 Advanced Broadcasting
# -----------------------------------------------

"""
Advanced Broadcasting
Automatically expands array shapes for elementwise operations
"""

a = np.array([[1], [2], [3]])  # Shape (3,1)
b = np.array([10, 20, 30])     # Shape (3,)
broadcast_result = a * b  # Shape becomes (3,3) due to broadcasting


# -----------------------------------------------
# 🔶 Performance Tricks
# -----------------------------------------------

"""
Performance Tricks
Use vectorize or fromfunction to write faster and cleaner NumPy code
"""

# np.vectorize: Convert function to apply on each element
def custom_func(x):
    return x ** 2 + 1

vectorized_func = np.vectorize(custom_func)
output = vectorized_func(np.array([1, 2, 3]))  # [2, 5, 10]

# np.fromfunction: Initialize array based on function logic
generated = np.fromfunction(lambda i, j: i + j, (3, 3), dtype=int)  # Grid of sums



print ("completed")
#  ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#  +                     ENDS OF NUM_PY                         +
#  ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++