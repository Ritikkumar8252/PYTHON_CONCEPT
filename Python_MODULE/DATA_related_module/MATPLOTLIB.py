# =============================================================
#   Matplotlib - Complete Notes : RITIK KUMAR                   
# -------------------------------------------------------------
#   Covers: Introduction → Advanced Topics
#   Includes: Inline docstrings & comments for quick revision
# =============================================================
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.dates as mdates
import datetime as dt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd

""" Why multiple imports are needed

matplotlib.pyplot as plt → main plotting functions.
numpy as np → for numeric arrays & math (almost always needed with Matplotlib).
matplotlib.dates as mdates → functions for working with date formatting in plots.
datetime as dt → Python's built-in date/time handling (for real date objects).
from mpl_toolkits.mplot3d import Axes3D → enables 3D plotting support.
pandas as pd → for working with tabular data that you might plot."""

"""
DATA VISUALIZATION - MASTER NOTES
Covers: Concepts → Tools → Python Libraries
Includes: Inline docstrings & examples for revision
"""

# ==========================================================
# 1. WHAT IS DATA VISUALIZATION?
# ==========================================================
"""
Data visualization is the process of representing data graphically
to make trends, patterns, and outliers easier to understand.
It helps in:
- Understanding data quickly
- Identifying relationships
- Detecting anomalies
- Communicating results effectively
"""

# 2. TYPES OF DATA VISUALIZATION
"""
1. Univariate: Single variable plots (Histogram, Box plot)
2. Bivariate: Two-variable plots (Scatter, Line)
3. Multivariate: Multi-variable plots (Heatmaps, Pair plots)
4. Temporal: Time series plots
5. Geospatial: Maps (using libraries like Folium, GeoPandas)
"""

# 3. COMMON CHART TYPES
"""
- Line chart: Trends over time
- Bar chart: Category comparisons
- Histogram: Frequency distribution
- Pie chart: Proportions
- Scatter plot: Relationships between variables
- Heatmap: Matrix or correlation visualization
- Box plot: Distribution and outliers
"""

# 4. PYTHON LIBRARIES FOR DATA VISUALIZATION
"""
1. Matplotlib - Base plotting library (static, detailed control)
2. Seaborn - Statistical plots with better aesthetics (built on Matplotlib)
3. Plotly - Interactive, web-ready charts
4. Bokeh - Interactive dashboards
5. Altair - Declarative, simple syntax
6. Folium - Map visualizations
"""

# 5. USE CASES

"""
- Business dashboards
- Scientific data analysis
- Machine learning model evaluation
- Financial market analysis
- Social media trend tracking
"""

#NOTE:_______________________________________________________
#  1. HUMAN BRAIN UNDERSTAAND VISUAL 600000 TIME MORE FASTER THAN TEXTS
#____________________________________________________________________________

"""+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++"""

# ==========================================================
# 2. BASIC PLOTTING (PYLOT)
# ==========================================================
x = [1,2,3,4,5]
y = [10,20,30,40,50]

plt.plot(x, y)  # Plot y vs x
plt.title("Basic Sine Wave")  # Title for the plot
plt.show()  # Display the figure

"""
📌 Matplotlib Key Terms Reference

1. Data Point  
   - A single pair of values (x, y) representing a position on the plot.

2. X-axis & Y-axis  
   - Horizontal (x-axis) and vertical (y-axis) reference lines of the plot.

3. Figure  
   - The overall container for your entire visualization.
   - Created with: plt.figure() or plt.subplots().

4. Axes  
   - The area inside the Figure where data is plotted (includes the x and y axes).
   - A Figure can have multiple Axes (subplots).

5. Plot  
   - The actual representation of data (line, scatter, bar, etc.).
   - Example: plt.plot(x, y)

6. Marker  
   - Symbol used to show individual data points.
   - Examples: 'o' (circle), 's' (square), '^' (triangle).

7. Line Style (linestyle / ls)  
   - Pattern of the connecting line between points.
   - Examples: '-' (solid), '--' (dashed), ':' (dotted).

8. Color  
   - Defines the color of lines, markers, or other elements.
   - Examples: 'r' (red), '#00ff00' (hex code), (0.1, 0.2, 0.5) (RGB tuple).

9. Legend  
   - Box showing labels for different plotted lines or data.
   - Created with: plt.legend()

10. Label  
    - Text description of a data series (used in legends).
    - Passed via `label='text'` in plotting functions.

11. Title  
    - Text heading for the plot.
    - Example: plt.title("Sales Data")

12. Grid  
    - Background grid lines to improve readability.
    - Example: plt.grid(True)

13. Function  
    - A block of code that performs a task (e.g., plt.plot()).

14. Method  
    - A function that belongs to an object (e.g., fig.savefig()).

15. Parameter  
    - A variable accepted by a function or method.
    - Example: color='red' is a parameter in plt.plot()

16. Keyword Argument (kwarg)  
    - A parameter specified by name.
    - Example: plt.plot(x, y, linewidth=2) → linewidth is a kwarg.

17. Object-Oriented API  
    - Using Figure and Axes objects directly for more control:
      fig, ax = plt.subplots()
      ax.plot(x, y)

18. DPI (Dots Per Inch)  
    - Resolution setting for figures (affects image clarity).
    - Example: plt.figure(dpi=300)

19. Backend  
    - The part of Matplotlib that handles rendering (display or file saving).
    - Examples: 'TkAgg' (interactive), 'Agg' (image output only).
"""

# ==========================================================
# 3. COMMON PYLOT FUNCTIONS
# ==========================================================
plt.plot(x, y, label="Sine")  # 'label' is used for legend
plt.xlabel("X-axis")  # Label for x-axis
plt.ylabel("Y-axis")  # Label for y-axis
plt.grid(True)  # Show grid lines
plt.legend()  # Show legend with labels
plt.show()

"""+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++"""

# ===============================
# Matplotlib - Object-Oriented API (OOA)
# ===============================
"""
1. DEFINITION:
---------------
- OOA means using Matplotlib by creating and controlling `Figure` and `Axes` objects directly.
- Instead of using only `plt.function_name()` (state-based), we work with object methods like `ax.plot()`.
- More flexible and organized for complex/multiple plots.

2. WHY USE OOA:
---------------
- Better control over multiple plots in the same figure.
- Cleaner code for custom layouts.
- Works well in large projects (passing Axes/Figure to functions).
- Avoids state-based confusion from pyplot.

3. BASIC STRUCTURE:
-------------------
Figure  →  Contains one or more Axes.
Axes    →  The actual plot area (has x/y axis, labels, title, grid, etc.).
"""
# 4. BASIC WORKFLOW:
# ------------------
# Step 1: Import libraries
import matplotlib.pyplot as plt
import numpy as np

# Step 2: Create data
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Step 3: Create Figure & Axes
fig, ax = plt.subplots()  # fig = Figure object, ax = Axes object

# Step 4: Use Axes methods to plot
ax.plot(x, y, label="Sine Wave", color="blue", linestyle="--", marker="o")
ax.set_xlabel("X Axis")        # Set X label
ax.set_ylabel("Y Axis")        # Set Y label
ax.set_title("Sine Function")  # Set title
ax.grid(True)                  # Show grid
ax.legend()                    # Show legend

# Step 5: Display figure
plt.show()

# 5. MULTIPLE PLOTS (Subplots):
# -----------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.plot(x, np.sin(x), color="red")
ax1.set_title("Sine")
ax2.plot(x, np.cos(x), color="green")
ax2.set_title("Cosine")
plt.show()

# 6. IMPORTANT METHODS:
# ---------------------
# Figure Methods:
- fig.savefig("filename") #  → Save figure to file.
- fig.add_axes()         # → Add Axes manually.

# Axes Methods:
- ax.plot(x, y, ...)     # → Plot data.
- ax.set_xlabel("label") # → Set X axis label.
- ax.set_ylabel("label") # → Set Y axis label.
- ax.set_title("title")  # → Set plot title.
- ax.legend()            # → Display legend.
- ax.grid(True/False)   #  → Show/hide grid.



# Import required library
import matplotlib.pyplot as plt
import numpy as np

# -------------------------------------------------------
# 1. Create some sample data
# -------------------------------------------------------
x = np.linspace(0, 10, 100)  # X values from 0 to 10 (100 points)
y = np.sin(x)                # Y values as sine of x

# -------------------------------------------------------
# 2. Create a Figure and Axes using OOA
# -------------------------------------------------------
# fig : the entire figure window
# ax  : the plotting area inside the figure
fig, ax = plt.subplots(figsize=(8, 5))  # figsize=(width, height) in inches

# -------------------------------------------------------
# 3. Plot data using Axes methods (not plt.plot directly)
# -------------------------------------------------------
ax.plot(
    x, y,                     # Data
    label="Sine Wave",        # Legend label
    color="blue",             # Line color
    linestyle="--",           # Line style: dashed
    marker="o"                # Marker shape: circle
)

# -------------------------------------------------------
# 4. Customize the plot using Axes methods
# -------------------------------------------------------
ax.set_xlabel("X Axis")           # Label for X-axis
ax.set_ylabel("Y Axis")           # Label for Y-axis
ax.set_title("Sine Function - OOA")  # Title for the plot
ax.grid(True)                     # Add grid lines
ax.legend()                       # Show legend

# -------------------------------------------------------
# 5. Display the plot
# -------------------------------------------------------
plt.show()

# -------------------------------------------------------
# 6. Multiple Axes example in one Figure
# -------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))  # 1 row, 2 columns

# Plot on first Axes
ax1.plot(x, np.sin(x), color="red")
ax1.set_title("Sine")

# Plot on second Axes
ax2.plot(x, np.cos(x), color="green")
ax2.set_title("Cosine")

plt.show()
"""
KEY TERMS in OOA:
- Figure: The full window or page where plots live
- Axes: A section of the figure where data is drawn (contains X/Y axis)
- Method: A function that belongs to an object (e.g., ax.plot())
- Parameter: Value passed into a method (e.g., color="red")
- Keyword Argument: Named parameter in a method call
- Object-Oriented API: Using objects (fig, ax) to control plotting
- DPI: Dots Per Inch, affects figure resolution
- Backend: The rendering engine Matplotlib uses (e.g., TkAgg, Agg)
"""

# ---------------------------------------------------
# Matplotlib Plotting Functions - Revision Notes
# ---------------------------------------------------
"""
This file demonstrates different plotting functions in Matplotlib.
Each section shows an example with explanation in comments.
"""

# Import matplotlib for plotting and numpy for data
import matplotlib.pyplot as plt
import numpy as np

# Create sample data
x = np.linspace(0, 10, 100)   # Generate 100 points between 0 and 10
y = np.sin(x)                 # Y values = sine of x
y2 = np.cos(x)                # Y values = cosine of x
y3 = np.exp(0.1 * x)          # Y values = exponential curve
categories = ["A", "B", "C", "D"]  # Labels for bar chart
values = [3, 7, 5, 9]             # Values for bar chart

"""+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++"""

# -----------------------------------------------------------------
# 1. Line Plot (most common type of plot)
# -----------------------------------------------------------------
"""Line Plot
Purpose: Shows the relationship/trend between two continuous variables.
How it works: Connects data points with straight lines.
Use case:
To see how a variable changes over time (e.g., stock price vs. days).
When order of data matters."""
# plt.plot() is used to draw line graphs
# Arguments: (x, y, label, color, linestyle, marker)

plt.plot(x, y, label="Sine", color="blue", linestyle="--", marker="o")
plt.plot(x, y2, label="Cosine", color="red")
plt.title("Line Plot Example")   # Title of the plot
plt.xlabel("X Axis")             # X-axis label
plt.ylabel("Y Axis")             # Y-axis label
plt.legend()                     # Show legend for lines
plt.grid(True)                   # Add grid lines
plt.show()                       # Display the plot

# -----------------------------------------------------------------
# 2. Scatter Plot (for individual points)
# -----------------------------------------------------------------
"""Scatter Plot
Purpose: Shows the distribution/relationship of two sets of values without connecting them.
How it works: Plots individual data points as dots.
Use case:
To check correlation between variables (e.g., study hours vs. exam marks).
To detect patterns, outliers, or clusters in data."""
# plt.scatter() creates scatter plots instead of lines

plt.scatter(x, y, color="green", marker="*", label="Points")
plt.title("Scatter Plot Example")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.legend()
plt.show()

# -----------------------------------------------------------------
# 3. Bar Chart (vertical bars)
# -----------------------------------------------------------------
# plt.bar(categories, values) → draws vertical bars
plt.bar(categories, values, color="purple")
plt.title("Bar Chart Example")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()

# -----------------------------------------------------------------
# 4. Horizontal Bar Chart
# -----------------------------------------------------------------
# plt.barh(categories, values) → horizontal version of bar chart
plt.barh(categories, values, color="orange")
plt.title("Horizontal Bar Chart Example")
plt.xlabel("Values")
plt.ylabel("Categories")
plt.show()

# -----------------------------------------------------------------
# 5. Histogram (distribution of continuous data)
# -----------------------------------------------------------------
# plt.hist(data, bins) → divides data into bins and shows frequency
data = np.random.randn(1000)  # 1000 random values from normal distribution
plt.hist(data, bins=30, color="red", edgecolor="black")
plt.title("Histogram Example")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()

# -----------------------------------------------------------------
# 6. Pie Chart (percentage distribution)
# -----------------------------------------------------------------
# plt.pie(sizes, labels, autopct, startangle) → creates a pie chart
sizes = [30, 25, 20, 25]
labels = ["Apple", "Banana", "Mango", "Orange"]
plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
plt.title("Pie Chart Example")
plt.show()

# -----------------------------------------------------------------
# 7. Stack Plot (stacked data over x-axis)
# -----------------------------------------------------------------
# plt.stackplot(x, y1, y2, ...) → fills areas stacked on top of each other
days = [1, 2, 3, 4, 5]
sleep = [7, 8, 6, 11, 7]
work = [8, 7, 7, 8, 8]
exercise = [1, 1, 2, 1, 2]
plt.stackplot(days, sleep, work, exercise, labels=["Sleep", "Work", "Exercise"])
plt.title("Stack Plot Example")
plt.xlabel("Days")
plt.ylabel("Hours")
plt.legend(loc="upper left")
plt.show()

# -----------------------------------------------------------------
# 8. Fill Between (shaded area under a curve)
# -----------------------------------------------------------------
# plt.fill_between(x, y) → fills area between curve and x-axis
plt.plot(x, y3, color="blue", label="exp(0.1x)")
plt.fill_between(x, y3, alpha=0.3, color="blue")  # alpha = transparency
plt.title("Fill Between Example")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.legend()
plt.show()

# -----------------------------------------------------------------
# 9. Box Plot (shows distribution, median, outliers)
# -----------------------------------------------------------------
# plt.boxplot(data) → statistical representation of dataset
data = np.random.randn(100)  # 100 random values
plt.boxplot(data)
plt.title("Box Plot Example")
plt.show()

# -----------------------------------------------------------------
# 10. Multiple Subplots in one Figure
# -----------------------------------------------------------------
# plt.subplots(rows, cols) → creates multiple plots side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))  # 1 row, 2 columns
ax1.plot(x, y, color="red")    # First subplot → sine wave
ax1.set_title("Sine Wave")
ax2.plot(x, y2, color="blue")  # Second subplot → cosine wave
ax2.set_title("Cosine Wave")
plt.show()

# -----------------------------------------------------------------
# 📌 SUMMARY OF FUNCTIONS:
# - plt.plot()        → Line plots
# - plt.scatter()     → Scatter plots
# - plt.bar()         → Vertical bar charts
# - plt.barh()        → Horizontal bar charts
# - plt.hist()        → Histogram
# - plt.pie()         → Pie chart
# - plt.stackplot()   → Stack plot
# - plt.fill_between()→ Fill area under curves
# - plt.boxplot()     → Box plot (statistics)
# - plt.subplots()    → Multiple plots in one figure
# -----------------------------------------------------------------

"""+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++"""

# ==========================================================
# 5. SUBPLOTS & LAYOUT ADJUSTMENTS
# ==========================================================
"""
- Subplots allow multiple plots in the same figure.
- Layout adjustments help avoid overlapping text, labels, and titles.
"""

import matplotlib.pyplot as plt
import numpy as np

# Create x values from 0 to 10 (100 points evenly spaced)
x = np.linspace(0, 10, 100)
y1 = np.sin(x)   # sine function values
y2 = np.cos(x)   # cosine function values

# -------------------------------------------------
# 1. BASIC SUBPLOTS (side by side plots)
# -------------------------------------------------
fig, ax = plt.subplots(1, 2)  # 1 row, 2 columns → two Axes objects

# Plot sine curve on first subplot
ax[0].plot(x, y1, color="blue")
ax[0].set_title("Sine Function")  # set subplot title

# Plot cosine curve on second subplot
ax[1].plot(x, y2, color="red")
ax[1].set_title("Cosine Function")

plt.show()  # show both plots together


# -------------------------------------------------
# 2. MULTI-ROW SUBPLOTS (2x2 grid)
# -------------------------------------------------
fig, axs = plt.subplots(2, 2, figsize=(8, 6))  
# Creates 2 rows × 2 columns = 4 subplots
# axs is a 2D numpy array of Axes objects

axs[0, 0].plot(x, np.sin(x), color="blue")
axs[0, 0].set_title("Sine")

axs[0, 1].plot(x, np.cos(x), color="red")
axs[0, 1].set_title("Cosine")

axs[1, 0].plot(x, np.tan(x), color="green")
axs[1, 0].set_title("Tangent")

axs[1, 1].plot(x, np.exp(-x), color="purple")
axs[1, 1].set_title("Exponential Decay")

plt.show()


# -------------------------------------------------
# 3. LAYOUT ADJUSTMENTS USING tight_layout()
# -------------------------------------------------
fig, axs = plt.subplots(2, 2, figsize=(8, 6))

# Fill each subplot with data
axs[0, 0].plot(x, y1); axs[0, 0].set_title("Sine")
axs[0, 1].plot(x, y2); axs[0, 1].set_title("Cosine")
axs[1, 0].plot(x, np.tan(x)); axs[1, 0].set_title("Tangent")
axs[1, 1].plot(x, np.exp(-x)); axs[1, 1].set_title("Exponential")

# Fix overlapping text automatically
plt.tight_layout()

plt.show()


# -------------------------------------------------
# 4. CUSTOM LAYOUT ADJUSTMENTS USING subplots_adjust()
# -------------------------------------------------
fig, axs = plt.subplots(2, 2, figsize=(8, 6))

# Same plots as before
axs[0, 0].plot(x, y1); axs[0, 0].set_title("Sine")
axs[0, 1].plot(x, y2); axs[0, 1].set_title("Cosine")
axs[1, 0].plot(x, np.tan(x)); axs[1, 0].set_title("Tangent")
axs[1, 1].plot(x, np.exp(-x)); axs[1, 1].set_title("Exponential")

# Manual adjustment of spacing
plt.subplots_adjust(
    left=0.1,    # space from left edge
    right=0.95,  # space from right edge
    top=0.9,     # space from top
    bottom=0.1,  # space from bottom
    wspace=0.4,  # horizontal space between subplots
    hspace=0.6   # vertical space between subplots
)

plt.show()

"""+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++"""

# ==========================================================
# 6. SAVING FIGURES
# ==========================================================
import matplotlib.pyplot as plt
import numpy as np

# -------------------------------------------------
# DATA
# -------------------------------------------------
x = np.linspace(0, 10, 100)   # 100 points from 0 to 10
y = np.sin(x)

# -------------------------------------------------
# CREATE FIGURE & PLOT
# -------------------------------------------------
plt.plot(x, y, color="blue", label="Sine Curve")
plt.title("Sine Function")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.legend()

# -------------------------------------------------
# SAVING FIGURE
# -------------------------------------------------
# plt.savefig("filename.png")       # save as PNG (default DPI = 100)
# plt.savefig("filename.jpg")       # save as JPEG
# plt.savefig("filename.pdf")       # save as PDF (vector format)
# plt.savefig("filename.svg")       # save as SVG (vector format)

# Optional parameters:
# dpi   = resolution (dots per inch, higher = better quality)
# bbox_inches = "tight" → trims extra white space around figure
# transparent = True    → background becomes transparent

plt.savefig("sine_plot.png", dpi=300, bbox_inches="tight", transparent=True)

# -------------------------------------------------
# SHOW FIGURE
# -------------------------------------------------
plt.show()

"""+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++"""
# ==========================================================
# 7. VISUALISING DATA WITH PANDAS + MATPLOTLIB
# ==========================================================
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
df = pd.DataFrame({
    'Year': [2018, 2019, 2020, 2021],
    'Revenue': [100, 120, 90, 150]
})
df.plot(x='Year', y='Revenue', kind='bar', title="Company Revenue")
plt.show()

# ==========================================================
# 8. ADVANCED / MISSING TOPICS
# ==========================================================

# (A) LINE & MARKER CUSTOMIZATION
"""
- color: line color (name, RGB, or hex)
- linestyle: '-', '--', '-.', ':'        
- linewidth: thickness of the line
- marker: shape for data points ('o', '^', 's', etc.)
- alpha: transparency (0 to 1)
"""
plt.plot(x, y, color='purple', linestyle='--', linewidth=2, marker='o', markersize=6, alpha=0.8)
plt.show()

# (B) AXIS CONTROL
"""
- xlim/ylim: Set min & max limits of axis
- xticks: Custom tick positions
- labels: Custom tick labels
"""
plt.plot(x, y)
plt.xlim(2, 8)
plt.ylim(-0.5, 1)
plt.xticks([2, 4, 6, 8], labels=['Two', 'Four', 'Six', 'Eight'])
plt.show()

# (C) LEGENDS & ANNOTATIONS
"""
- legend(loc): Place legend at specific location
- annotate: Add text with optional arrow
"""
plt.plot(x, y, label='Sine Wave')
plt.legend(loc='upper right') 
plt.annotate("Peak", xy=(1.57, 1), xytext=(3, 0.8),
             arrowprops=dict(facecolor='black', arrowstyle='->'))
plt.show()

# (D) ADVANCED LAYOUT (GridSpec)
"""
GridSpec: Allows flexible subplot arrangement
"""
fig = plt.figure()
gs = fig.add_gridspec(2, 2)
ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[0, 1])
ax3 = fig.add_subplot(gs[1, :])
ax1.plot(x, y)
ax2.bar(range(5), np.random.rand(5))
ax3.scatter(x, y)
plt.show()

# (E) WORKING WITH DATES
"""
matplotlib.dates: Format dates on axes
"""
dates = [dt.datetime(2025, 8, i+1) for i in range(7)]
values = [10, 15, 20, 18, 25, 22, 30]
plt.plot(dates, values)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%d-%b'))
plt.show()

# (F) INTERACTIVE MODE
"""
- plt.ion(): Turn on interactive plotting (real-time updates)
- plt.pause(): Pause for seconds between updates
- plt.ioff(): Turn off interactive plotting
"""
plt.ion()
for i in range(3):
    plt.plot(np.random.rand(10))
    plt.pause(0.5)
plt.ioff()


# (G) STYLES & THEMES
"""
- plt.style.use('style_name'): Apply a pre-built style
Try: 'ggplot', 'seaborn', 'dark_background', 'bmh'
"""
plt.style.use('ggplot')
plt.plot(x, y)
plt.show()

# (H) 3D PLOTTING
"""
mpl_toolkits.mplot3d: Enables 3D plotting
plot_surface: Creates a 3D surface plot
"""
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
X = np.linspace(-5, 5, 50)
Y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(X, Y)
Z = np.sin(np.sqrt(X**2 + Y**2))
ax.plot_surface(X, Y, Z, cmap='viridis')
plt.show()

# ==========================================================
# 9. ADDITIONAL ADVANCED VISUALIZATIONS
# ==========================================================

# (A) Contour Plot
X, Y = np.meshgrid(np.linspace(-3, 3, 100), np.linspace(-3, 3, 100))
Z = np.sin(np.sqrt(X**2 + Y**2))
plt.contourf(X, Y, Z, cmap='coolwarm')
plt.colorbar(label='Z Value')
plt.title("Contour Plot Example")
plt.show()

# (B) Heatmap using plt.imshow()
matrix = np.random.rand(5, 5)
plt.imshow(matrix, cmap='viridis', interpolation='nearest')
plt.colorbar()
plt.title("Heatmap Example")
plt.show()

# (C) Logarithmic Scale
x = np.linspace(0.1, 100, 100)
y = x**2
plt.plot(x, y)
plt.xscale('log')
plt.yscale('log')
plt.title("Log-Log Scale Plot")
plt.show()

# (D) Basic Animation (Optional)
import matplotlib.animation as animation
fig, ax = plt.subplots()
x = np.linspace(0, 2*np.pi, 100)
line, = ax.plot(x, np.sin(x))

def update(frame):
    line.set_ydata(np.sin(x + frame / 10))
    return line,

ani = animation.FuncAnimation(fig, update, frames=100, interval=50, blit=True)
plt.show()


print("commplete")
# +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++