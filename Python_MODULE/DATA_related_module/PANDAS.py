# =============================================================
#   Pandas - Complete Notes : RITIK KUMAR                   
# -------------------------------------------------------------
#   Covers: Introduction → Advanced Topics
#   Includes: Inline docstrings & comments for quick revision
# =============================================================


# ------------------------------------------------------------
# WHAT IS DATA MANIPULATION?
# ------------------------------------------------------------

"""
Data manipulation means changing or restructuring data 
to make it more organized, clean, and useful for analysis.

WHY IT'S IMPORTANT:
- Raw data is often messy (missing values, duplicates, wrong formats).
- Before analysis, we need to prepare data so it's accurate and usable.

EXAMPLES IN PANDAS:
1. Selecting specific rows/columns
2. Filtering based on conditions
3. Sorting data
4. Adding or deleting columns
5. Handling missing values (NaN)
6. Renaming columns
7. Changing data types
8. Combining datasets (merge, join, concatenate)
"""
# ------------------------------------------------------------
# WHAT IS DATA ANALYSIS?
# ------------------------------------------------------------
"""
Data analysis means examining, cleaning, transforming, 
and interpreting data to find useful information.

WHY IT'S IMPORTANT:
- Helps to identify patterns, trends, and relationships.
- Supports decision-making based on evidence.

EXAMPLES IN PANDAS:
1. Descriptive statistics (mean, median, min, max)
2. Grouping data and calculating summaries
3. Creating pivot tables
4. Counting unique values
5. Time series analysis
6. Simple visualizations

------------------------------------------------------------
PANDAS FUNCTIONS USED:
- Data Manipulation:
  .loc[], .iloc[], .drop(), .rename(), .fillna(), .astype(), .merge(), .concat()
- Data Analysis:
  .mean(), .sum(), .count(), .groupby(), .describe(), .value_counts(), .pivot_table()
"""
# ============================================================
# WHAT IS PANDAS?
# ============================================================
"""
Pandas is a Python library for data analysis and manipulation.
It works with structured data (rows and columns) similar to Excel
or SQL tables.

NAME ORIGIN:
- "Pandas" comes from "Panel Data" (term in statistics).

WHY USE PANDAS?
- Read data from files (CSV, Excel, JSON, SQL, etc.)
- Clean and prepare messy data
- Filter, sort, and group data
- Merge or join multiple datasets
- Perform statistical and mathematical operations
- Visualize data quickly (integrates with Matplotlib/Seaborn)

MAIN DATA STRUCTURES:
1. Series    -> 1-D labeled array (like a column in Excel) ,homogenos array, size immutable
2. DataFrame -> 2-D labeled table (like a spreadsheet), hetrogenos ,size mutable

DEPENDENCIES:
- Built on NumPy for fast numerical operations.
- Works well with other data science libraries.

"""

# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                          PANDAS SERIES                                 >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
"""
Definition:
- A Series is a one-dimensional labeled array in Pandas.
- It can hold any data type: integers, floats, strings, Python objects, etc.
- Labels are called the "index" (like row names in a table).

Key Points:
1. Similar to a column in a spreadsheet or DataFrame.
2. Index is by default 0, 1, 2, ... but you can set custom labels.
3. Supports vectorized operations and broadcasting.
4. Can be created from lists, NumPy arrays, dictionaries, or scalar values.

Why Use Series?
---------------
- Useful for storing and working with single-column data.
- Supports fast indexing, slicing, filtering, and aggregation.
- Integrates seamlessly with DataFrames for column-level operations.

Creation Examples:
------------------
"""
import pandas as pd

# From a Python list
data = [10, 20, 30, 40]
s1 = pd.Series(data)
print(s1)  
""" 0    10
    1    20
    2    30
    3    40
    dtype: int64
                """

# From a list with custom index
s2 = pd.Series(data, index=['a', 'b', 'c', 'd'])
print(s2)

# From a dictionary
data_dict = {'a': 10, 'b': 20, 'c': 30}
s3 = pd.Series(data_dict)
print(s3)

# From a scalar value (repeats for given index)
s4 = pd.Series(data, index=['x', 'y', 'z'])
print(s4)

# acess value from panda series
# name  your own indices in pandas series
# acess value from panda series with labels

#----------------------------------------------------
# PANDAS SERIES - ATTRIBUTES & METHODS
"""
ATTRIBUTES (Give info about the Series):
----------------------------------------
- .index       → Returns the index labels
- .values      → Returns data as a NumPy array
- .dtype       → Returns data type of the Series
- .name        → Name of the Series
- .shape       → Shape (rows,columns) of the Series
- .size        → Number of elements
- .ndim        → Number of dimensions (always 1 for Series)

METHODS (Perform operations on Series):
----------------------------------------
- .head(n)     → First n rows (default 5)
- .tail(n)     → Last n rows (default 5)
- .describe()  → Summary statistics for numeric data
- .sum()       → Sum of values
- .mean()      → Mean of values
- .max()/.min()→ Maximum / Minimum values
- .sort_values() → Sort by values
- .sort_index()  → Sort by index labels
- .unique()    → Unique values
- .value_counts() → Frequency count of values
"""

import pandas as pd

# Create a Pandas Series
sales = pd.Series([120, 150, 90, 200, 180],
                  index=['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
                  name='sales')

print("\n--- Series ---\n", sales)

# ===== ATTRIBUTES =====
print("\nIndex labels:", sales.index)     # Index object
print("Values:", sales.values)            # NumPy array
print("Data type:", sales.dtype)          # int64, float64, etc.
print("Series name:", sales.name)         # 'sales'
print("Shape:", sales.shape)              # (5,)
print("Size:", sales.size)                # 5
print("Dimensions:", sales.ndim)          # 1

# ===== METHODS =====
print("\nFirst 3 values:\n", sales.head(3))
print("\nLast 2 values:\n", sales.tail(2))
print("\nSummary statistics:\n", sales.describe())
print("\nSum of sales:", sales.sum())
print("Mean sales:", sales.mean())
print("Max sales:", sales.max(), "Min sales:", sales.min())
print("\nSorted by values:\n", sales.sort_values())
print("\nSorted by index:\n", sales.sort_index())
print("\nUnique values:", sales.unique())
print("\nValue counts:\n", sales.value_counts())
print(sales.info())
"""
WHAT IS .hasnans?
- A Boolean (True/False) attribute that tells you
  whether the Series contains any NaN (missing) values.

USAGE:
series.hasnans

RETURNS:
- True  → If at least one NaN is present.
- False → If no NaN is present.

NOTE:
- Works for both numeric and non-numeric data.
- Does not count None in object dtype if it's not treated as NaN.
"""

import pandas as pd
import numpy as np

# Example Series without NaN
sales_no_nan = pd.Series([120, 150, 90], name='sales_no_nan')
print("\nSeries without NaN:\n", sales_no_nan)
print("Contains NaN?:", sales_no_nan.hasnans)  # False

# Example Series with NaN
sales_with_nan = pd.Series([120, np.nan, 90], name='sales_with_nan')
print("\nSeries with NaN:\n", sales_with_nan)
print("Contains NaN?:", sales_with_nan.hasnans)  # True

# ---------------------------------------------------
# COMBINING TWO PANDAS SERIES
"""
WAYS TO COMBINE:
1. Concatenate → pd.concat([series1, series2])
   - Stacks series vertically (default axis=0)
   - Keep or reset index with ignore_index=True

2. Element-wise operations → series1 + series2, etc.
   - Aligns by index labels
   - Missing labels get NaN in result

3. Combine with fill method → series1.add(series2, fill_value=0)
   - Same as arithmetic but fills NaN before operation

4. Join as columns → pd.concat([series1, series2], axis=1)
   - Creates a DataFrame with both Series as columns
"""

import pandas as pd

# Create two Series
s1 = pd.Series([10, 20, 30], index=['a', 'b', 'c'], name='S1')
s2 = pd.Series([40, 50, 60], index=['b', 'c', 'd'], name='S2')

print("\n--- Series 1 ---\n", s1)
print("\n--- Series 2 ---\n", s2)

# ===== 1. Concatenate (stack vertically) =====
combined_vertical = pd.concat([s1, s2])
print("\n--- Concatenated Vertically ---\n", combined_vertical)

# ===== 2. Element-wise addition =====
added = s1 + s2
print("\n--- Element-wise Addition (Align by Index) ---\n", added)

# ===== 3. Element-wise addition with fill_value =====
added_fill = s1.add(s2, fill_value=0)
print("\n--- Addition with fill_value=0 ---\n", added_fill)

# ===== 4. Combine as columns in a DataFrame =====
combined_columns = pd.concat([s1, s2], axis=1)
print("\n--- Combined as Columns ---\n", combined_columns)

# ----------------------------------------------------------------
# INDEXING IN PANDAS SERIES

# Purpose:
# - To access specific data from a Series either by label (index name) or by position (integer location).
print("INDEXING IN PANDAS") 
print()
# TYPES OF INDEXING:
# 1. Label-based indexing (.loc)
#    - Uses the Series index labels.
#    - Slices are inclusive of the end label.
#    - Example:
import pandas as pd
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s.loc['a'])           # Single label → 10
print(s.loc[['a', 'c']])    # Multiple labels
print(s.loc['a':'c'])       # Slice from 'a' to 'c' (inclusive)

# 2. Location-based indexing (.iloc)
#    - Uses the integer position (0-based index).
#    - Slices exclude the end position.
#    - Example:
print(s.iloc[0])            # First element → 10
print(s.iloc[[0, 2]])       # Elements at positions 0 and 2
print(s.iloc[0:2])          # Slice from position 0 to 1
"""
KEY DIFFERENCES:
- .loc → label-based, slice end is inclusive.
- .iloc → position-based, slice end is exclusive.
- Even if index is numeric, .loc uses labels and .iloc uses positions.

BEST PRACTICES:
- Use .loc and .iloc explicitly for clarity.
- Avoid relying on just s[] when index is numeric to prevent confusion.
"""

# MODIFYING A PANDAS SERIES
# -------------------------
"""
# Purpose:
# - To update, replace, or transform values in a Series after creation.
# - Useful for data cleaning, corrections, and preprocessing.
"""
# COMMON METHODS:
# --------------------------------------------------------
# 1. Update values by index label
#    Example:
import pandas as pd
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
s['b'] = 25  # Update single value
print(s)

# 2. Update multiple values by list of labels
#    Example:
s[['a', 'c']] = [15, 35]
print(s)

# 3. Update values by position (.iloc)
#    Example:
s.iloc[0] = 12
print(s)

# 4. Conditional update
#    Example:
s[s > 20] = 99
print(s)
# All values greater than 20 are replaced with 99

# 5. Replace values using .replace()
#    Example:
s.replace(99, 50, inplace=True)
print(s)

# 6. Apply a function to modify values (.apply or vectorized ops)
#    Example:
s = s * 2  # Multiply all values by 2
print(s)

# OR
s = s.apply(lambda x: x + 5)
print(s)
"""
KEY POINTS:
--------------------------------------------------------
- Use label-based indexing (s['label']) when the index is meaningful.
- Use position-based indexing (.iloc) when order matters more than labels.
- Always be cautious with inplace updates; they modify the original Series.
- Conditional updates are powerful for bulk modifications.
- For large data, prefer vectorized operations (e.g., s * 2) over loops for speed.
"""

# CONDITIONAL INDEXING IN PANDAS SERIES
# -------------------------------------
"""
Purpose:
- To filter data in a Series based on one or more conditions.
- Returns a new Series with only the values that meet the condition(s).

BASIC SYNTAX:
    s[condition]
"""
# EXAMPLES:
# --------------------------------------------------------
# 1. Single condition
import pandas as pd
s = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])
print(s[s > 20])
    # Output:
    # c    30
    # d    40

# 2. Multiple conditions using logical operators:
   # - AND → &
   # - OR  → |
   # - NOT → ~
   # NOTE: Enclose each condition in parentheses when combining.

   #  Example:
print(s[(s > 15) & (s < 35)])  
# Values greater than 15 AND less than 35

print(s[(s < 15) | (s > 35)])
# Values less than 15 OR greater than 35

print(s[~(s > 25)])
# Values NOT greater than 25

# 3. Using equality checks:
print(s[s == 20])   # Values equal to 20
print(s[s != 20])   # Values not equal to 20
"""
KEY POINTS:
--------------------------------------------------------
- Always use `&`, `|`, and `~` instead of `and`, `or`, `not` for Pandas objects.
- Each condition must be wrapped in parentheses.
- Returns a filtered Series without modifying the original unless assigned back.
- Useful for quick data exploration and preprocessing.

BEST PRACTICE:
--------------------------------------------------------"""
filtered = s[(s > 15) & (s < 35)]
print(filtered)



# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                      PANDAS DATAFRAME                                  >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>

"""
Definition:
- A DataFrame is a two-dimensional labeled data structure in Pandas.
- It has rows (index) and columns (labels), similar to a spreadsheet or SQL table.
- Each column in a DataFrame is actually a Pandas Series.

Key Points:
1. Can hold different data types in different columns (int, float, string, etc.).
2. Allows indexing by row labels and column labels.
3. Supports powerful data manipulation, cleaning, merging, grouping, and analysis.
4. Columns are ordered but can be rearranged.

Why Use DataFrame?
------------------
- Ideal for structured/tabular data.
- Easy to read from and write to various file formats (CSV, Excel, JSON, SQL, etc.).
- Supports large datasets with efficient performance.

Creation Examples:
------------------
"""
import pandas as pd

# From a dictionary of lists
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['Kolkata', 'Delhi', 'Chennai']
}
df1 = pd.DataFrame(data)
print(df1)

# From a list of dictionaries
data_list = [
    {'Name': 'Alice', 'Age': 25, 'City': 'Kolkata'},
    {'Name': 'Bob', 'Age': 30, 'City': 'Delhi'},
]
df2 = pd.DataFrame(data_list)
print(df2)

# From a NumPy array with column names
import numpy as np
import pandas as pd
arr = np.array([[1, 2], [3, 4]])
df3 = pd.DataFrame(arr, columns=['A', 'B'])
print(df3)
#==========================================================================
"""
Common Attributes & Methods of DATA FRAME:
-----------------------------------------
1. df.head(n=5)
   - Returns the first `n` rows of the DataFrame.
   - Default: n=5.

2. df.tail(n=5)
   - Returns the last `n` rows of the DataFrame.
   - Default: n=5.

3. df.sample(n=None, frac=None, random_state=None)
   - Returns random rows from the DataFrame.
   - Use `n` to specify number of rows.
   - Use `frac` to specify fraction of total rows.
   - `random_state` for reproducibility.

4. df.info()
   - Shows summary of DataFrame: column names, data types,
     non-null counts, and memory usage.

5. df.describe(include=None, exclude=None)
   - Shows descriptive statistics (count, mean, std, min, quartiles, max)
     for numerical columns by default.
   - Use `include='all'` to show stats for all columns.

6. df.shape
   - Returns a tuple (rows, columns) representing DataFrame size.

7. df.columns
   - Returns column names.

8. df.index
   - Returns index (row labels).

9. df.dtypes
   - Returns data type of each column.

------------------------------------------------------------
EXAMPLE USAGE:
"""
import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank'],
    'Age': [25, 30, 35, 40, 45, 50],
    'City': ['Kolkata', 'Delhi', 'Chennai', 'Mumbai', 'Pune', 'Bangalore']
}
df = pd.DataFrame(data)

# View first 3 rows
print(df.head(3))
# View last 2 rows
print(df.tail(2))
# View 2 random rows
print(df.sample(n=2, random_state=42))
# DataFrame info
df.info()
# Summary statistics
print(df.describe())
# Shape (rows, columns)
print(df.shape)
# Column names
print(df.columns)
# Row index
print(df.index)
# Data types
print(df.dtypes)
# No. of Dimenshionn
print(df.ndim)
# For Transpose
print(df.T)

#==========================================================================
# iloc[row_index, column_index] → Access by integer position

# Example DataFrame
import pandas as pd

df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D'],
    'Age': [25, 30, 35, 40],
    'Salary': [1000, 2000, 3000, 4000]
})

print(df)
# Output:
#   Name  Age  Salary
# 0    A   25    1000
# 1    B   30    2000
# 2    C   35    3000
# 3    D   40    4000

# 1. Access a single row by index
print(df.iloc[0])       # First row (index 0)
print(df.iloc[2])       # Third row (index 2)

# 2. Access multiple rows by index range
print(df.iloc[0:2])     # First two rows (index 0 & 1)

# 3. Access a single column by index
print(df.iloc[:, 1])    # Second column (Age)

# 4. Access multiple columns by index
print(df.iloc[:, 0:2])  # First two columns (Name, Age)

# 5. Access a specific cell by row & column index
print(df.iloc[1, 2])    # Row 1, Column 2 → Salary of B (2000)

# 6. Access multiple specific cells
print(df.iloc[[0, 2], [1, 2]])  # Age & Salary of rows 0 and 2

#=======================================================================
# .loc[] → Access rows and columns by their LABELS (names)

import pandas as pd

# Example DataFrame with custom row labels
df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D'],
    'Age': [25, 30, 35, 40],
    'Salary': [1000, 2000, 3000, 4000]
}, index=['row1', 'row2', 'row3', 'row4'])

print(df)
#       Name  Age  Salary
# row1     A   25    1000
# row2     B   30    2000
# row3     C   35    3000
# row4     D   40    4000

# 1. Access a single row by label
print(df.loc['row1'])  

# 2. Access multiple rows by labels
print(df.loc[['row1', 'row3']])

# 3. Access a single column by label
print(df.loc[:, 'Age'])  

# 4. Access multiple columns by labels
print(df.loc[:, ['Name', 'Salary']])

# 5. Access specific rows & columns by labels
print(df.loc['row2', 'Salary'])  
# Output: 2000

# 6. Access a range of rows (inclusive in .loc)
print(df.loc['row1':'row3', :])  

# 7. Conditional selection with labels
print(df.loc[df['Age'] > 30, ['Name', 'Salary']])

# NOTE:
# - Row label names come from df.index
# - Column label names come from df.columns
# - .loc[] is INCLUSIVE when slicing by labels
#==============================================================================
# Create DataFrame with custom labels using index=
df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D'],
    'Age': [25, 30, 35, 40],
    'Salary': [1000, 2000, 3000, 4000]
},
index=['emp1', 'emp2', 'emp3', 'emp4'])  # Custom row labels

print(df)
#       Name  Age  Salary
# emp1     A   25    1000
# emp2     B   30    2000
# emp3     C   35    3000
# emp4     D   40    4000

# Access using .loc[] (label-based indexing)
print(df.loc['emp1'])               # Row with label 'emp1'
print(df.loc[['emp2', 'emp4']])     # Multiple rows
print(df.loc['emp3', 'Salary'])     # Specific cell (row label, column label)
print(df.loc['emp1':'emp3', :])     # Range of rows (inclusive)
#==============================================================================
# ITERATING OVER A PANDAS DATAFRAME USING FOR LOOP

import pandas as pd

# Sample DataFrame
df = pd.DataFrame({
    'Name': ['A', 'B', 'C'],
    'Age': [25, 30, 35],
    'Salary': [1000, 2000, 3000]
}, index=['emp1', 'emp2', 'emp3'])

print(df)

# 1. Iterate over column names
for col in df:
    print("Column:", col)

# 2. Iterate over rows (index + row data)
for index, row in df.iterrows():
    print(f"{index} → Name: {row['Name']}, Age: {row['Age']}")

# 3. Iterate using itertuples() (faster than iterrows)
for row in df.itertuples():
    print(row.Index, row.Name, row.Age, row.Salary)

# 4. Iterate over values only (NumPy array style)
for row in df.values:
    print(row)  # Each row as a NumPy array

# NOTE:
# - iterrows() → returns (index, Series) pairs, slower for large DataFrames.
# - itertuples() → returns named tuples, much faster, but column names become attributes.
# - Direct df[col] iteration is for columns.
# - Avoid heavy loops; Pandas is optimized for vectorized operations.

# ==========================================================================
# JOINING PANDAS DATAFRAMES

import pandas as pd

# Sample DataFrames
df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['A', 'B', 'C']
})

df2 = pd.DataFrame({
    'id': [1, 2, 4],
    'age': [25, 30, 40]
})

print("DF1:\n", df1)
print("DF2:\n", df2)
#JOIN TWO DATA FRAME
df3 = df1.join(df2)
print(df3)
# 1. Using merge() → works like SQL joins
# INNER JOIN → only matching keys in both DataFrames
inner_join = pd.merge(df1, df2, on='id', how='inner')
print("\nINNER JOIN:\n", inner_join)

# LEFT JOIN → all rows from left DF, match from right DF
left_join = pd.merge(df1, df2, on='id', how='left')
print("\nLEFT JOIN:\n", left_join)

# RIGHT JOIN → all rows from right DF, match from left DF
right_join = pd.merge(df1, df2, on='id', how='right')
print("\nRIGHT JOIN:\n", right_join)

# OUTER JOIN → all rows from both, fill NaN where no match
outer_join = pd.merge(df1, df2, on='id', how='outer')
print("\nOUTER JOIN:\n", outer_join)

# 2. Joining on different column names
df3 = pd.DataFrame({'emp_id': [1, 2, 3], 'dept': ['HR', 'IT', 'Finance']})
df4 = pd.DataFrame({'id': [1, 2, 4], 'salary': [1000, 2000, 3000]})

merge_diff_names = pd.merge(df3, df4, left_on='emp_id', right_on='id', how='inner')
print("\nJOIN on different column names:\n", merge_diff_names)

# 3. Using join() → joins on index by default
df5 = pd.DataFrame({'age': [25, 30, 35]}, index=['A', 'B', 'C'])
df6 = pd.DataFrame({'salary': [1000, 2000, 3000]}, index=['A', 'B', 'D'])
join_on_index = df5.join(df6, how='outer')  # how: 'left', 'right', 'inner', 'outer'
print("\nJOIN on index:\n", join_on_index)

# NOTE:
# - merge() → joins on columns or keys (like SQL).
# - join() → joins on index (or on a key if specified).
# - how → 'inner', 'left', 'right', 'outer' defines join type.

# ===================================================
# PANDAS CONCATENATION - PRACTICE FILE

# This script demonstrates:
# 1. Row-wise concatenation
# 2. Column-wise concatenation
# 3. Concatenation with hierarchical keys
import pandas as pd

# SAMPLE DATAFRAMES
df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['A', 'B', 'C']
})

df2 = pd.DataFrame({
    'id': [4, 5],
    'name': ['D', 'E']
})

print("=== DF1 ===")
print(df1, "\n")
print("=== DF2 ===")
print(df2, "\n")

# 1. ROW-WISE CONCATENATION (axis=0)
df_row = pd.concat([df1, df2], ignore_index=True)
print("=== ROW-WISE CONCATENATION ===")
print(df_row, "\n")

# 2. COLUMN-WISE CONCATENATION (axis=1)
df_col = pd.concat([df1, df2], axis=1)
print("=== COLUMN-WISE CONCATENATION ===")
print(df_col, "\n")

# 3. CONCATENATION WITH HIERARCHICAL KEYS
df_keys = pd.concat([df1, df2], keys=['Group1', 'Group2'])
print("=== CONCATENATION WITH HIERARCHICAL KEYS ===")
print(df_keys, "\n")

# --------------------------------------------------------
# CONDITIONAL INDEXING IN PANDAS
"""
Purpose:
- To filter rows in a DataFrame or elements in a Series based on logical conditions.
- Useful for data selection, cleaning, and analysis.

BASIC SYNTAX:
df[condition]
# condition → Boolean expression that returns True/False for each row.
"""
# EXAMPLES:

import pandas as pd

# Sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'City': ['Kolkata', 'Delhi', 'Chennai', 'Delhi']
}
df = pd.DataFrame(data)

# 1. Simple condition: Age > 28
print(df[df['Age'] > 28])
# Returns rows where Age > 28

# 2. Multiple conditions using & (AND) and | (OR)
print(df[(df['Age'] > 28) & (df['City'] == 'Delhi')])
# Rows where Age > 28 AND City = Delhi

# 3. Using ~ for NOT
print(df[~(df['City'] == 'Delhi')])
# Rows where City is NOT Delhi

# 4. With isin() for multiple matches
print(df[df['City'].isin(['Delhi', 'Kolkata'])])
# Rows where City is either Delhi or Kolkata

# 5. String condition using str.contains()
print(df[df['Name'].str.contains('a', case=False)])
# Rows where Name contains 'a' (case-insensitive)
"""
KEY POINTS:
--------------------------------------------------------
- Always wrap each condition in parentheses when using & or |.
- Use & (AND), | (OR), and ~ (NOT) for combining conditions, not 'and', 'or', 'not'.
- Boolean mask length must match DataFrame length.
- Works for both Series and DataFrames.
"""
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                      CATEGORICAL DATA                                  >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>

"""WHAT IS A CATEGORICAL SERIES?
- A Series with a fixed set of possible values (categories).
- Used when data has repeating labels or belongs to a limited group.
- Saves memory and can improve performance.

WAYS TO CREATE:
1. Directly using dtype="category"
2. Using pd.Categorical() constructor

BENEFITS:
- Smaller memory footprint for repeated strings
- Easier to sort by category order
- Can set an order for categories"""

import pandas as pd

# ===== 1. Create directly with dtype="category" =====
colors = pd.Series(['Red', 'Blue', 'Green', 'Red', 'Blue'],
                   dtype="category",
                   name="Colors")
print("\n--- Categorical Series (direct) ---\n", colors)
print("Categories:", colors.cat.categories)  # List of categories
print("Data type:", colors.dtype)

# ===== 2. Create using pd.Categorical() =====
sizes = pd.Series(pd.Categorical(['Small', 'Medium', 'Large', 'Small'],
                                 categories=['Small', 'Medium', 'Large'],
                                 ordered=True),
                  name="Sizes")
print("\n--- Categorical Series (with order) ---\n", sizes)
print("Categories:", sizes.cat.categories)
print("Is ordered?:", sizes.cat.ordered)

"""WHAT IS CATEGORICAL DATA IN A DATAFRAME?
- Columns in a DataFrame where values come from a fixed set (categories).
- Useful for repeated text values like colors, sizes, regions, etc.
- Saves memory and can speed up operations.

WAYS TO CREATE:
1. Create normally, then convert column to category using astype("category").
2. Use pd.Categorical() while creating DataFrame.

BENEFITS:
- Smaller memory usage for repeated strings.
- Can assign a logical order to categories.
- Faster grouping and sorting.
"""

import pandas as pd

# ===== 1. Create normally, then convert to category =====
df = pd.DataFrame({
    'Product': ['A', 'B', 'C', 'A', 'B'],
    'Color': ['Red', 'Blue', 'Green', 'Red', 'Blue'],
    'Size': ['Small', 'Medium', 'Large', 'Small', 'Medium']
})

# Convert specific columns to categorical type
df['Color'] = df['Color'].astype('category')
df['Size'] = pd.Categorical(df['Size'],
                            categories=['Small', 'Medium', 'Large'],
                            ordered=True)

print("\n--- DataFrame with Categorical Columns ---\n", df)
print("\nData types:\n", df.dtypes)

# ===== 2. Access category info =====
print("\nColor categories:", df['Color'].cat.categories)
print("Size categories:", df['Size'].cat.categories)
print("Is Size ordered?:", df['Size'].cat.ordered)

# ===== 3. Get category codes =====
print("\nColor codes:\n", df['Color'].cat.codes)
print("\nSize codes:\n", df['Size'].cat.codes)
# -------------------------------------------------------------
# COMMON .cat ACCESSOR METHODS:
"""
.cat.categories         → List categories
.cat.ordered            → Check if ordered
.cat.codes              → Get integer codes for categories
.cat.rename_categories()→ Rename category labels
.cat.add_categories()   → Add new categories
.cat.remove_categories()→ Remove specific categories
.cat.remove_unused_categories() → Drop categories not present in data
.cat.reorder_categories()→ Change order of categories
.cat.set_categories()   → Set/replace categories
"""

import pandas as pd

# Create a categorical Series
sizes = pd.Series(pd.Categorical(
    ['Small', 'Medium', 'Large', 'Small', 'Medium'],
    categories=['Small', 'Medium', 'Large'],
    ordered=True
), name="Sizes")

print("\n--- Original Series ---\n", sizes)

# ===== 1. Check categories and order =====
print("\nCategories:", sizes.cat.categories)
print("Is ordered?:", sizes.cat.ordered)

# ===== 2. Get category codes =====
print("\nCategory codes:", sizes.cat.codes)

# ===== 3. Rename categories =====
sizes = sizes.cat.rename_categories({'Small': 'S', 'Medium': 'M', 'Large': 'L'})
print("\nRenamed categories:\n", sizes)

# ===== 4. Add a new category =====
sizes = sizes.cat.add_categories(['XL'])
print("\nAfter adding 'XL' category:\n", sizes.cat.categories)

# ===== 5. Remove unused categories =====
sizes = sizes.cat.remove_unused_categories()
print("\nAfter removing unused categories:\n", sizes.cat.categories)

# ===== 6. Reorder categories =====
sizes = sizes.cat.reorder_categories(['M', 'S', 'L', 'XL'], ordered=True)
print("\nAfter reordering categories:\n", sizes.cat.categories)
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <           READ DATA FROM A CSV FILE INTO A DATAFRAME                   >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>

"""
FUNCTION:
    pd.read_csv(filepath, **options)

DESCRIPTION:
- Reads a CSV (Comma-Separated Values) file and loads it into
  a Pandas DataFrame.
- CSV files are plain text where each line represents a row
  and columns are separated by commas (or another delimiter).

COMMON PARAMETERS:
- filepath_or_buffer : str or URL
- sep                : delimiter (default=',')
- header             : row number to use as column names (default=0)
- names              : custom column names
- index_col          : column(s) to use as row labels
- usecols            : read only selected columns
- nrows              : number of rows to read
- skiprows           : skip first N rows
- na_values          : strings to recognize as NaN
- encoding           : file encoding (e.g., 'utf-8', 'latin1')

ADVANTAGES:
- Easy to load structured data.
- Can handle large files efficiently with 'chunksize'.

EXAMPLE:
"""
import pandas as pd

# # Reading a CSV file into a DataFrame
df = pd.read_csv('D:\PYTHON_COURSE\data.csv')

# Display first 5 rows
print(df.head()) 
print()

"""
Example CSV file content (data.csv):
Name,Age,City
Alice,25,Delhi
Bob,30,Mumbai
Charlie,35,Bangalore

OUTPUT:
      Name  Age       City
0    Alice   25      Delhi
1      Bob   30     Mumbai
2  Charlie   35  Bangalore
"""
# Reading CSV with custom options
import pandas as pd

df_custom = pd.read_csv('D:\PYTHON_COURSE\data.csv', index_col='Name', usecols=['Name','City'])
print(df_custom)
print()
#for excel we use 'pd.read_excel("path")'
"""
OUTPUT:
             City
Name
Alice       Delhi
Bob        Mumbai
Charlie  Bangalore
"""

# ============================================================
# ENCODING IN pd.read_csv()

"""
WHAT IS ENCODING?
- Encoding defines how characters (letters, symbols, numbers) 
  are stored in a file.
- Different encodings handle special characters differently.

COMMON ENCODINGS:
1. UTF-8  (Unicode Transformation Format - 8 bit)
   - Default in Pandas (if not specified).
   - Supports most world languages (English, Hindi, Chinese, emojis, etc.).
   - Best choice for files with mixed or international text.

2. latin1  (ISO-8859-1)
   - Supports Western European characters (é, ñ, ü, etc.).
   - Useful if file has accents or special European letters
     that cause "UnicodeDecodeError" in UTF-8.
   - Can also be used as a fallback to read almost any file
     without decoding errors (but might misinterpret some characters).

WHEN TO USE:
- UTF-8 → Use for modern files, multilingual data, or if unsure.
- latin1 → Use if:
    1. Reading old files from Europe/Latin America.
    2. Getting `UnicodeDecodeError` with UTF-8.
    3. File is created by software with ISO-8859-1 default.

EXAMPLES:
"""

import pandas as pd

# Default (UTF-8)
df_utf = pd.read_csv('D:\PYTHON_COURSE\data.csv', encoding='utf-8')
print()
# # Using latin1 (fallback if UTF-8 fails)
df_latin = pd.read_csv('D:\PYTHON_COURSE\data.csv', encoding='latin1')
print()
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <               SELECT, ADD, DELETE IN A PANDAS DATAFRAME                >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
"""
1. SELECT MULTIPLE COLUMNS:
   df[['col1', 'col2']] → Returns DataFrame with specified columns.

2. ADD NEW COLUMN:
   - df['new_col'] = values
   - Values can be a list, Series, or calculated from other columns.

3. DELETE COLUMNS:
   - df.drop('col_name', axis=1, inplace=False)
   - axis=1 means column
   - inplace=True modifies original DataFrame

4. DELETE ROWS:
   - df.drop(index_label, axis=0, inplace=False)
   - axis=0 means row
   - Can pass index labels or index numbers

NOTE:
- inplace=True changes the DataFrame permanently.
- Without inplace, it returns a new DataFrame.
"""

import pandas as pd

# Sample DataFrame
df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D'],
    'Math': [85, 90, 78, 92],
    'Science': [88, 76, 95, 89],
    'English': [90, 85, 88, 91]
})

print("\n--- Original DataFrame ---\n", df)

# ===== 1. SELECT MULTIPLE COLUMNS =====
selected = df[['Name', 'Math', 'English']]
print("\nSelected Columns:\n", selected)

# ===== 2. ADD NEW COLUMN =====
df['Total'] = df['Math'] + df['Science'] + df['English']
print("\nAfter Adding 'Total' Column:\n", df)

# ===== 3. DELETE A COLUMN =====
df_no_english = df.drop('English', axis=1)
print("\nAfter Deleting 'English' Column:\n", df_no_english)

# ===== 4. DELETE MULTIPLE COLUMNS =====
df_no_subjects = df.drop(['Math', 'Science'], axis=1)
print("\nAfter Deleting 'Math' & 'Science':\n", df_no_subjects)

# ===== 5. DELETE A ROW BY INDEX =====
df_no_row1 = df.drop(1, axis=0)  # Drops row with index 1
print("\nAfter Deleting Row with index 1:\n", df_no_row1)

# ===== 6. DELETE MULTIPLE ROWS =====
df_no_rows = df.drop([0, 2], axis=0)
print("\nAfter Deleting Rows 0 & 2:\n", df_no_rows)

# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                 ITERATING OVER ROWS & COLUMNS IN PANDAS                >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
"""
WHY ITERATE?
- Sometimes needed for custom processing.
- But vectorized operations are faster, so use iteration only if necessary.

ITERATING OVER ROWS:
----------------------------------------
1. df.iterrows():
   - Returns (index, Series) for each row.
   - Slower, but easy to use.
2. df.itertuples():
   - Returns named tuples (faster than iterrows).
   - Access columns as attributes (row.colname).

ITERATING OVER COLUMNS:
----------------------------------------
1. for col_name in df:
   - Loops through column names.
2. df.items():
   - Returns (column_name, Series) pairs.

NOTE:
- Prefer vectorized operations (df['col'] + df['col2']) instead of loops.
- Loops are fine for learning or small datasets.
"""

import pandas as pd

# Sample DataFrame
df = pd.DataFrame({
    'Name': ['A', 'B', 'C'],
    'Math': [85, 90, 78],
    'Science': [88, 76, 95]
})

print("\n--- Original DataFrame ---\n", df)

# ===== 1. Iterate over rows using iterrows() =====
print("\nIterating with iterrows():")
for idx, row in df.iterrows():
    print(f"Index: {idx}, Name: {row['Name']}, Math: {row['Math']}")

# ===== 2. Iterate over rows using itertuples() =====
print("\nIterating with itertuples():")
for row in df.itertuples(index=True):
    print(f"Index: {row.Index}, Name: {row.Name}, Science: {row.Science}")

# ===== 3. Iterate over columns (names only) =====
print("\nIterating column names:")
for col in df:
    print(col)

# ===== 4. Iterate over columns with items() =====
print("\nIterating with items():")
for col_name, series in df.items():
    print(f"Column: {col_name}")
    print(series.values)
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                           SORTING IN PANDAS                            >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
"""
TWO MAIN METHODS:
1. sort_values() → Sort DataFrame/Series by column(s) or values.
2. sort_index()  → Sort by index labels.

COMMON PARAMETERS:
- by: Column name or list of columns to sort by (only for DataFrame).
- axis: 0 for rows (default), 1 for columns.
- ascending: True (default) for ascending, False for descending.
- inplace: True to modify the original object, False to return a new one.
- na_position: 'last' (default) or 'first' to place NaNs.

NOTES:
- sort_values() can sort by multiple columns with different ascending order.
- sort_index() sorts the index (row labels or column labels if axis=1).
"""

import pandas as pd

# Sample DataFrame
df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D'],
    'Math': [85, 90, 78, 92],
    'Science': [88, 76, 95, 89]
})

print("\n--- Original DataFrame ---\n", df)

# ===== 1. Sort by a single column (Math ascending) =====
df_sorted_math = df.sort_values(by='Math')
print("\nSorted by Math (ascending):\n", df_sorted_math)

# ===== 2. Sort by multiple columns (Science descending, Math ascending) =====
df_sorted_multi = df.sort_values(by=['Science', 'Math'], ascending=[False, True])
print("\nSorted by Science (desc) and Math (asc):\n", df_sorted_multi)

# ===== 3. Sort index (row labels) ascending =====
df_sorted_index = df.sort_index()
print("\nSorted by index:\n", df_sorted_index)

# ===== 4. Sort columns (axis=1) =====
df_sorted_cols = df.sort_index(axis=1)
print("\nSorted by column labels:\n", df_sorted_cols)

# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                    HANDLING DUPLICATES IN PANDAS                       >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
"""
COMMON TASKS:
- Detect duplicates → df.duplicated()
- Remove duplicates → df.drop_duplicates()
- Keep first/last occurrence when removing duplicates
- Consider subset of columns for duplicate check

METHODS:
- duplicated(subset=None, keep='first')
  → Returns Boolean Series marking duplicates
  → keep options: 'first' (default), 'last', False (mark all duplicates)
  
- drop_duplicates(subset=None, keep='first', inplace=False)
  → Removes duplicate rows
  → subset: list of columns to consider
  → keep: which duplicate to keep
  → inplace: modify original DataFrame if True

NOTE:
- Useful for data cleaning before analysis.
- Works similarly on Series.
"""

import pandas as pd

# Sample DataFrame with duplicates
df = pd.DataFrame({
    'ID': [1, 2, 2, 3, 4, 4, 4],
    'Name': ['A', 'B', 'B', 'C', 'D', 'D', 'D'],
    'Score': [85, 90, 90, 78, 92, 92, 92]
})

print("\n--- Original DataFrame ---\n", df)

# ===== 1. Detect duplicates =====
print("\nDuplicate rows (mark all except first occurrence):\n", df.duplicated())

# ===== 2. Detect duplicates based on subset of columns =====
print("\nDuplicates based on 'ID' and 'Name':\n", df.duplicated(subset=['ID', 'Name']))

# ===== 3. Remove duplicates, keep first occurrence =====
df_no_dup = df.drop_duplicates()
print("\nDataFrame after dropping duplicates (keep first):\n", df_no_dup)

# ===== 4. Remove duplicates, keep last occurrence =====
df_no_dup_last = df.drop_duplicates(keep='last')
print("\nDataFrame after dropping duplicates (keep last):\n", df_no_dup_last)

# ===== 5. Remove duplicates based on subset =====
df_no_dup_subset = df.drop_duplicates(subset=['ID'])
print("\nAfter dropping duplicates based on 'ID':\n", df_no_dup_subset)

# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <        STRING OPERATIONS , DATE AND TIME OPERATIONSIN PANDAS           >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>


# STRING OPERATIONS IN PANDAS
# ============================================
"""
- Use the `.str` accessor to apply vectorized string methods on Series.
- Works on Series of dtype 'object' or 'string'.

COMMON STRING METHODS:
- .lower() / .upper()       → Convert case
- .strip()                  → Remove whitespace
- .contains('sub')          → Check substring presence (returns Boolean)
- .replace('old', 'new')    → Replace substrings
- .split('delim')           → Split strings into lists
- .startswith('prefix')     → Check start of string
- .endswith('suffix')       → Check end of string
- .len()                    → Length of each string
"""

# DATE AND TIME OPERATIONS IN PANDAS
# ============================================
"""
- Use `pd.to_datetime()` to convert to datetime dtype.
- Access datetime components via `.dt` accessor.
- Supports date arithmetic, filtering, and resampling.

COMMON DATETIME METHODS:
- .dt.year / .month / .day
- .dt.hour / .minute / .second
- .dt.weekday / .dt.dayofweek
- .dt.strftime('%Y-%m-%d')  → Format dates as strings
- .dt.daysinmonth
- .dt.normalize()           → Set time to midnight
- pd.date_range()           → Generate datetime ranges
"""

import pandas as pd

# ===== STRING OPERATIONS =====
names = pd.Series(['Alice ', 'bob', 'Charlie', 'David', None])

print("\n--- Original Names ---\n", names)

print("\nLowercase:\n", names.str.lower())
print("Strip whitespace:\n", names.str.strip())
print("Contains 'a' (case-insensitive):\n", names.str.contains('a', case=False, na=False))
print("Replace 'a' with '@':\n", names.str.replace('a', '@', case=False))
print("Starts with 'C':\n", names.str.startswith('C', na=False))

# ===== DATE AND TIME OPERATIONS =====
dates = pd.Series(['2023-01-01', '2023-02-15', '2023-03-30', None])

# Convert to datetime dtype
dates_dt = pd.to_datetime(dates)

print("\n--- Dates as datetime ---\n", dates_dt)

print("\nYear:\n", dates_dt.dt.year)
print("Month:\n", dates_dt.dt.month)
print("Day:\n", dates_dt.dt.day)

# Filter dates after 2023-02-01
filtered = dates_dt[dates_dt > '2023-02-01']
print("\nDates after 2023-02-01:\n", filtered)

# Generate date range
date_range = pd.date_range(start='2023-01-01', periods=5, freq='D')
print("\nDate Range:\n", date_range)
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                           BROADCASTING IN PANDAS                       >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
"""
Purpose:
- Broadcasting allows applying an operation to an entire Pandas Series or DataFrame
  without explicitly looping through each element.
- Uses NumPy's broadcasting rules under the hood for fast, vectorized operations.

WHAT IT MEANS:
- When you perform arithmetic or comparison between:
    1) A Pandas object and a scalar (single value)
    2) A Pandas object and another Pandas object of compatible shape
  Pandas "broadcasts" the smaller object across the larger one.
"""
# BASIC EXAMPLES:
# --------------------------------------------------------
# 1. Series with a scalar:
import pandas as pd
s = pd.Series([10, 20, 30])
print(s + 5)   # Adds 5 to each element

# 2. DataFrame with a scalar:
df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
print(df * 10) # Multiplies all elements by 10

# 3. DataFrame with Series (row-wise broadcast):
s = pd.Series([100, 200])
print(df.add(s, axis=0))
    # Adds values [100, 200] to rows 0 and 1 respectively

# 4. DataFrame with Series (column-wise broadcast):
s = pd.Series({'A': 10, 'B': 20})
print(df + s)
    # Adds 10 to column 'A' and 20 to column 'B'
"""
KEY POINTS:
--------------------------------------------------------
- Broadcasting removes the need for manual loops, making operations faster.
- Shape compatibility matters:
    * Scalar works with any shape.
    * Series must match either row count (axis=0) or column count (axis=1).
    * Mismatched shapes cause alignment or NaN results.
- Operations are vectorized → much faster than Python loops.
- Works with arithmetic (+, -, *, /) and comparisons (>, <, ==).

"""


# ============================================
# REMOVE WHITESPACE AND SPECIAL CHARACTERS IN PANDAS
# ============================================
"""
REMOVE WHITESPACE:
- Use `.str.strip()` to remove leading and trailing whitespace.
- Use `.str.lstrip()` / `.str.rstrip()` to remove only left/right whitespace.
- Use `.str.replace()` with regex to remove all whitespace inside strings.

REMOVE SPECIAL CHARACTERS:
- Use `.str.replace()` with regex patterns to remove unwanted characters.
- Common regex patterns:
    - r'\W'  → Non-word characters (anything except letters, digits, _)
    - r'[^a-zA-Z0-9]' → Anything except alphanumeric characters

NOTE:
- Use `regex=True` explicitly in newer Pandas versions.
- Be careful with NaN values — use `.fillna('')` or `na=False` in some methods.
"""

import pandas as pd

# Sample Series with whitespace and special characters
data = pd.Series(['  hello!  ', 'p@nda$s#', '  space bar  ', None, 'clean_me!!'])

print("\n--- Original Data ---\n", data)

# ===== Remove leading/trailing whitespace =====
clean_ws = data.str.strip()
print("\nAfter strip():\n", clean_ws)

# ===== Remove all whitespace inside strings =====
clean_ws_all = data.str.replace(r'\s+', '', regex=True)
print("\nRemove all whitespace:\n", clean_ws_all)

# ===== Remove special characters (keep only letters and digits) =====
clean_special = data.str.replace(r'[^a-zA-Z0-9]', '', regex=True)
print("\nRemove special characters:\n", clean_special)


# ============================================
# GROUPING DATA IN PANDAS
# ============================================
"""
WHAT IS GROUPBY?
- Splits data into groups based on column(s).
- Applies aggregation, transformation, or filtering to each group.
- Useful for summarizing and analyzing data.

COMMON GROUPBY OPERATIONS:
- .groupby('col') → Group by single column
- .groupby(['col1', 'col2']) → Group by multiple columns
- Aggregation functions: .sum(), .mean(), .count(), .max(), .min(), .agg()

NOTE:
- The result is usually a DataFrame or Series with grouped index.
- Use reset_index() to convert grouped index back to columns.
"""

import pandas as pd

# Sample DataFrame
df = pd.DataFrame({
    'Team': ['A', 'A', 'B', 'B', 'C', 'C', 'C'],
    'Player': ['John', 'Mike', 'Anna', 'Tom', 'Kate', 'Sam', 'Lily'],
    'Points': [10, 15, 10, 20, 30, 25, 10],
    'Assists': [5, 7, 8, 6, 10, 9, 4]
})

print("\n--- Original DataFrame ---\n", df)

# ===== Group by single column and sum =====
grouped_team = df.groupby('Team').sum()
print("\nSum of points and assists by Team:\n", grouped_team)

# ===== Group by multiple columns and count =====
grouped_team_player = df.groupby(['Team', 'Player']).count()
print("\nCount by Team and Player:\n", grouped_team_player)

# ===== Aggregate with multiple functions =====
agg_funcs = df.groupby('Team').agg({
    'Points': ['sum', 'mean', 'max'],
    'Assists': ['mean', 'min']
})
print("\nMultiple aggregations by Team:\n", agg_funcs)

# ===== Reset index to flatten result =====
reset_df = grouped_team.reset_index()
print("\nGrouped result with reset index:\n", reset_df)


# ---------------------------
# RENAMING COLUMNS IN PANDAS
# -------------------------- 
"""
Purpose:
- To change the names of one or more columns in a DataFrame.
- Useful for:
    * Making column names more descriptive
    * Standardizing names for consistency
    * Fixing typos in column headers
"""
# METHOD 1: Using `rename()` (Preferred for selective renaming)
# --------------------------------------------------------
import pandas as pd
df = pd.DataFrame({
    'A': [1, 2],
    'B': [3, 4]
})

# Rename one or multiple columns
df.rename(columns={'A': 'Col1', 'B': 'Col2'}, inplace=True)

# Without inplace (returns new DataFrame)
df2 = df.rename(columns={'Col1': 'X'})

# Output:
#    Col1  Col2
# 0     1     3
# 1     2     4

# METHOD 2: Assigning directly to `df.columns` (Renames all at once)
# --------------------------------------------------------
df.columns = ['NewA', 'NewB']

# Output:
#    NewA  NewB
# 0     1     3
# 1     2     4

# METHOD 3: Rename using `set_axis()` (all columns)
# --------------------------------------------------------
df = df.set_axis(['X', 'Y'], axis=1, inplace=False)

# KEY POINTS:
# # --------------------------------------------------------
# - Use `rename()` when changing only specific column names.
# - Use `df.columns = [...]` when renaming all columns at once.
# - `inplace=True` modifies the DataFrame without creating a copy.
# - Renaming does not affect the data, only the labels.

"""
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
# <                           CLEANING A DATASET IN PANDAS                 >
# <<<<<=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=--=-=-=-=-=-=-=-=>>>>
"""
# Purpose:
# - Cleaning is the process of fixing or removing incorrect, incomplete,
#   duplicated, or irrelevant data before analysis.
# - Ensures that analysis results are accurate and reliable.

# COMMON CLEANING TASKS:
# --------------------------------------------------------
# 1. Handling Missing Values
    # Drop rows/columns with missing values
df.dropna(inplace=True)

# Fill missing values with a constant
df.fillna(0, inplace=True)

# Fill missing values with mean/median/mode
df['col1'].fillna(df['col1'].mean(), inplace=True)

# 2. Removing Duplicates
df.drop_duplicates(inplace=True)

# 3. Fixing Incorrect Data Types
df['col1'] = df['col1'].astype(float)  # Convert to float
df['date'] = pd.to_datetime(df['date'])  # Convert to datetime

# 4. Fixing Inconsistent Text / Formatting
    # Strip whitespace
df['Name'] = df['Name'].str.strip()

# Convert to lowercase/uppercase
df['City'] = df['City'].str.lower()

# 5. Replacing Incorrect or Outlier Values
df['Age'] = df['Age'].replace(-1, df['Age'].median())

# 6. Removing Unnecessary Columns
df.drop(columns=['Unused_Col'], inplace=True)

# 7. Renaming Columns for Clarity
df.rename(columns={'old_name': 'new_name'}, inplace=True)

# 8. Parsing Dates / Splitting Columns
df[['Year', 'Month', 'Day']] = df['date'].str.split('-', expand=True)

# 9. Encoding Categorical Variables
df['Gender'] = df['Gender'].map({'Male': 1, 'Female': 0})

# WHY IT MATTERS:
# --------------------------------------------------------
# - A clean dataset prevents errors in analysis.
# - Many ML models and statistical methods require no missing values.
# - Consistency in column names and formats makes collaboration easier.



# --------------------------
# LAMBDA FUNCTIONS IN PANDAS
# --------------------------
"""
Purpose:
- A lambda function is an anonymous (no-name) function used for short, one-time operations.
- In Pandas, lambda functions are often used with:
    * apply()
    * applymap()
    * map()
- They allow concise data transformations without defining a full function.

1. Syntax
--------------------------------------------------------
    lambda arguments: expression
"""
# 2. Using `lambda` with Pandas
# --------------------------------------------------------
# Apply to a Series (map or apply)
df['col1'] = df['col1'].apply(lambda x: x + 10)     # Add 10 to each value
df['col1'] = df['col1'].map(lambda x: x.upper())    # Convert to uppercase

# Apply to DataFrame rows/columns
df['sum_col'] = df.apply(lambda row: row['A'] + row['B'], axis=1)

# Applymap for element-wise transformation on the whole DataFrame
df = df.applymap(lambda x: x*2 if isinstance(x, (int, float)) else x)

# 3. Parameters in apply(), applymap(), map()
# --------------------------------------------------------
# apply(func, axis)   -> axis=0 (apply on columns), axis=1 (apply on rows)
# map(func)           -> works only on Series
# applymap(func)      -> works on DataFrame element-wise

# WHY IT MATTERS:
# --------------------------------------------------------
# - Saves time by avoiding extra function definitions.
# - Useful for quick data transformations.
# - Makes code shorter and cleaner.

# BEST PRACTICES:
# --------------------------------------------------------
# - Use lambda for short logic; if logic is complex, define a normal function.
# - Be mindful of performance on large DataFrames — vectorized Pandas operations are faster.

# -------------------------------------
# DATA READING AND FORMATTING IN PANDAS
# -------------------------------------
"""
Purpose:
- Data reading: Load datasets from files (CSV, Excel, JSON, SQL, etc.) into Pandas DataFrame.
- Data formatting: Adjust column names, data types, and values for consistent analysis.
"""

# 1. READING DATA
# --------------------------------------------------------
# Reading CSV file
df = pd.read_csv("data.csv", encoding='utf-8')  # utf-8 handles most cases; use 'latin1' for special characters

# Reading Excel file
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")

# Reading JSON file
df = pd.read_json("data.json")

# Reading from SQL
import sqlite3
conn = sqlite3.connect("database.db")
df = pd.read_sql("SELECT * FROM table_name", conn)

# Common Parameters:
#     sep        -> Column separator (default: ',')
#     encoding   -> Character encoding ('utf-8', 'latin1')
#     header     -> Row number to use as column names
#     index_col  -> Column to set as index
#     usecols    -> Load only specific columns
#     nrows      -> Load limited number of rows

# 2. DATA FORMATTING
# --------------------------------------------------------
# Rename columns
df.rename(columns={"old_name": "new_name"}, inplace=True)

# Change data type
df['column_name'] = df['column_name'].astype(float)

# Format dates
df['date_column'] = pd.to_datetime(df['date_column'], format='%Y-%m-%d')

# Remove leading/trailing spaces
df.columns = df.columns.str.strip()
df['text_column'] = df['text_column'].str.strip()

# Replace values
df['gender'] = df['gender'].replace({'M': 'Male', 'F': 'Female'})

# Fill missing values
df['age'].fillna(df['age'].mean(), inplace=True)
"""
3. WHY IT MATTERS:
--------------------------------------------------------
- Proper data reading ensures you don't lose information or misinterpret it.
- Formatting standardizes the dataset for accurate analysis and visualization.

4. BEST PRACTICES:
--------------------------------------------------------
- Always inspect data after loading with df.head(), df.info(), df.describe().
- Choose correct encoding to prevent errors in text fields.
- Ensure column names are clean and consistent before analysis.
- Convert data types early to prevent calculation errors.
"""
print(" PANDAS COMPLETED ")