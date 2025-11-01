# ===============================================================
# SEABORN NOTES (Beginner to Advanced) : RITIK  KUMAR
# ===============================================================
"""
Seaborn is a Python data visualization library based on matplotlib.
It provides a high-level interface for drawing attractive and informative
statistical graphics.

Installation:
-------------
pip install seaborn

Import:
-------
import seaborn as sns
import matplotlib.pyplot as plt

Main Features:
--------------
1. Built on top of matplotlib (easier syntax).
2. Comes with built-in datasets.
3. Works well with pandas DataFrames.
4. Provides themes and color palettes.
5. Great for statistical plots.
"""

# ==========================
# 1. Basic setup and themes
# ==========================
import seaborn as sns
import matplotlib.pyplot as plt

# Set style (themes: "darkgrid", "whitegrid", "dark", "white", "ticks")
sns.set_style("darkgrid")

# Load built-in dataset
tips = sns.load_dataset("tips")

# =====================================
# 2. SEABORN: LOADING DATASETS
# =====================================

# a. Built-in Datasets
# --------------------
"""
Seaborn provides built-in datasets for practice, such as:
- "tips"        : Restaurant tips dataset
- "iris"        : Iris flower dataset
- "titanic"     : Titanic passenger dataset
- "penguins"    : Penguin species dataset
- "flights"     : Flight passengers dataset

These datasets can be loaded directly using sns.load_dataset().
"""

import seaborn as sns
import pandas as pd

# Load built-in dataset
tips = sns.load_dataset("tips")  # dataset name as string
print(tips.head())               # display first 5 rows
print(10*"-")
# Check dataset info
print(tips.info())
print(100*"-")
print(tips.describe())

# b. Loading CSV / Excel / Other Files
# ------------------------------------
"""
You can load external datasets using pandas and then use Seaborn plotting functions.
"""

# Example: Load a CSV file
# Loading external datasets using pandas

#   my_data = pd.read_csv("D:/data/my_dataset.csv")
#   print(my_data.head())

# Example: Load an Excel file

#   my_data = pd.read_excel("D:/data/my_dataset.xlsx")
#   print(my_data.head())

"""
c. Notes
---------
- sns.load_dataset() only works with built-in datasets.
- For your own datasets, always load with pandas (read_csv, read_excel, etc.).
- Once loaded, pass the DataFrame directly to Seaborn functions via the 'data' parameter.
- Example:
    sns.scatterplot(x="col1", y="col2", data=my_data)
"""



# ==========================
# 3. Basic plots
# ==========================

# 3.1 Scatter Plot
# Plots relationship between two numeric variables
sns.scatterplot(x="total_bill", y="tip", data=tips)
plt.title("Scatter Plot: Total Bill vs Tip")
plt.show()

# 3.2 Line Plot
# Good for trends across numeric variables
sns.lineplot(x="size", y="tip", data=tips)
plt.title("Line Plot: Party Size vs Tip")
plt.show()

# ==========================
# 4. Strip Plot
# ==========================
# Plots individual points along a categorical axis
# jitter=True spreads points horizontally to avoid overlap (default)
sns.stripplot(x="day", y="total_bill", data=tips, jitter=True, color="blue")
plt.title("Strip Plot: Total Bill by Day")
plt.show()

# With hue to separate by category (e.g., sex)
sns.stripplot(x="day", y="total_bill", hue="sex", data=tips, jitter=True, dodge=True)
plt.title("Strip Plot with Hue (Sex)")
plt.show()

# ==========================
# 5. Swarm Plot
# ==========================
# Similar to stripplot but points are adjusted to not overlap
sns.swarmplot(x="day", y="total_bill", data=tips, color="green")
plt.title("Swarm Plot: Total Bill by Day")
plt.show()

# With hue to separate by category (e.g., sex)
sns.swarmplot(x="day", y="total_bill", hue="sex", data=tips, dodge=True)
plt.title("Swarm Plot with Hue (Sex)")
plt.show()

"""
1. Use stripplot when you want a simple scatter of points along categories.
2. Use swarmplot when you want to avoid overlapping points and show all data clearly.
3. Both can take:
   - x, y : categorical and numeric columns
   - hue   : separate points by a category
   - dodge : separates points side-by-side by hue
   - jitter: spreads points horizontally to reduce overlap (stripplot)
4. swarmplot can be slower for very large datasets since it computes positions for each point.
5. You can combine stripplot and swarmplot with other plots (e.g., boxplot or violinplot) to show both summary stats and individual data points.
"""

# ==========================
# 6. Categorical plots
# ==========================
"""
These plots are mainly used for categorical data visualization.

1. Bar Plot    -> Shows mean (or other estimator) of a numerical variable across categories.
2. Count Plot  -> Shows count of occurrences of each category.
3. Box Plot    -> Shows distribution of data, median, quartiles, and outliers.
4. Violin Plot -> Combines boxplot with KDE for showing distribution shape.

Dataset used: seaborn's "tips"
"""

#  BAR PLOT
"""
- Default: Shows mean of 'y' for each category in 'x'.
- Can change estimator (like median, sum, etc.).
"""
sns.barplot(x="sex", y="tip", data=tips, estimator=sum, palette="pastel")
plt.title("Bar Plot: Total Tips by Gender")
plt.show()

# COUNT PLOT
"""
- Similar to barplot, but only counts occurrences of categories.
- No need to specify 'y'.
"""
sns.countplot(x="day", data=tips, palette="muted")
plt.title("Count Plot: Number of Records per Day")
plt.show()

#  BOX PLOT
"""
- Displays distribution using 5-number summary:
  Minimum, Q1, Median, Q3, Maximum + Outliers.
- Useful for spotting spread, skewness, and outliers.
"""
sns.boxplot(x="day", y="total_bill", data=tips, hue="sex", palette="Set2")
plt.title("Box Plot: Total Bill by Day (with Gender)")
plt.show()

#  VIOLIN PLOT
"""
- Combines box plot + KDE (density curve).
- Shows distribution shape (thicker = more data density).
"""
sns.violinplot(x="day", y="total_bill", data=tips, hue="sex", split=True, palette="coolwarm")
plt.title("Violin Plot: Total Bill by Day (Split by Gender)")
plt.show()

"""
1. Bar Plot vs Count Plot:
   - Bar plot: numeric summary (mean/sum/median) across categories.
   - Count plot: frequency of categories.

2. Box Plot vs Violin Plot:
   - Box plot: good for median/outlier detection.
   - Violin plot: adds KDE for better distribution insight.

3. hue: Adds grouping within each category.
4. palette: Controls color theme.
"""

# ==========================
# 7. Distribution plots
# ==========================

# Histogram + KDE
# - kde=True adds the smoothed density curve on top of histogram
sns.histplot(tips["total_bill"], kde=True)
plt.title("Histogram of Total Bill")
plt.show()

"""
- A KDE Plot shows the probability density of a continuous variable.
- It's a smoothed version of a histogram.
- Useful for understanding the distribution shape of data.
- Works best with continuous (numeric) data.

Dataset: seaborn's "tips"
"""
# KDE Plot
# - shade=True fills the area under the curve
sns.kdeplot(tips["total_bill"], shade=True)
plt.title("KDE Plot of Total Bill")
plt.show()

"""
1. Histogram is good for seeing how data is distributed in bins.
2. KDE is good for seeing a smooth estimate of the distribution.
3. You can combine both using histplot(kde=True) to show frequency + density.
4. Additional parameters:
   - bins : number of histogram bins
   - color : color of the plot
   - alpha : transparency
   - multiple : stacking multiple histograms
5. KDE can also take bw_adjust parameter to control smoothness.
"""

# ==========================================
# 8. REGRESSION PLOTS
# ==========================================
"""
Regression plots are used to visualize the relationship between two numeric variables
and fit a regression line. Seaborn provides `regplot` and `lmplot`.

- regplot: Plots a scatterplot with a linear regression line.
- lmplot: Similar to regplot but works at a higher level and supports facets.
"""
# 1. regplot
# ---------------------------
# sns.regplot() parameters:
# - x, y : numeric columns
# - data : DataFrame
# - ci   : confidence interval for regression line (default 95)
# - scatter_kws : dictionary for scatter plot style
# - line_kws    : dictionary for line style

sns.regplot(x="total_bill", y="tip", data=tips, 
            scatter_kws={"color":"blue", "s":50},  # scatter point color & size
            line_kws={"color":"red"})              # regression line color

plt.title("Regression Plot: Tip vs Total Bill")
plt.show()

# 2. lmplot
# ---------------------------
# sns.lmplot() parameters:
# - x, y : numeric columns
# - data : DataFrame
# - hue  : separate regression lines by category
# - col, row : create facets for subplots
# - height : figure height
# - aspect : aspect ratio

sns.lmplot(x="total_bill", y="tip", hue="sex", data=tips, height=5, aspect=1.2)
plt.title("LM Plot with Hue (Sex)")  # For lmplot, better to set title after plt.suptitle
plt.show()
"""
1. regplot is simple for single regression lines.
2. lmplot is higher-level and allows faceting by rows/columns or hue.
3. Both plots show scatter points + regression line by default.
4. To remove the scatter points: scatter=False
5. To fit other types of regressions (logistic, polynomial):
   - order=n : polynomial regression of degree n
   - logistic=True : logistic regression
6. You can customize colors and size using scatter_kws and line_kws.
7. Useful for exploring linear relationships between numeric variables.
"""

# ==========================
# 9. Advanced plots
# ==========================

#  -> HEAT MAP
"""
- A Heatmap is a 2D representation of data where values are represented by colors.
- Commonly used for correlation matrices, pivot tables, or frequency counts.
- Makes it easy to spot patterns, clusters, and high/low values.

Dataset: seaborn's "flights" (pivot table of passengers by month & year)
"""

import seaborn as sns
import matplotlib.pyplot as plt
# Load dataset
flights = sns.load_dataset("flights")

# Convert dataset into a pivot table (rows=month, columns=year, values=passengers)
flights_pivot = flights.pivot_table(index="month", columns="year", values="passengers")

# 1. Basic Heatmap
# ---------------------------
sns.heatmap(flights_pivot)
plt.title("Basic Heatmap of Flights Dataset")
plt.show()

# 2. Heatmap with Color & Annotations
# --------------------------------------

"""
- cmap : sets colormap (e.g. "coolwarm", "viridis", "Blues")
- annot=True : displays values inside cells
- fmt : number format (e.g. "d" for integer, ".1f" for float)
"""
sns.heatmap(flights_pivot, cmap="coolwarm", annot=True, fmt="d")
plt.title("Heatmap with Annotations")
plt.show()

# 3. Customization
# ---------------------------

"""
- linewidths : adds grid lines between cells
- linecolor  : color of grid lines
- cbar       : show/hide color bar
- robust     : ignore outliers when choosing colormap range
"""
sns.heatmap(flights_pivot, cmap="YlGnBu", annot=True, linewidths=0.5, linecolor="black", cbar=True)
plt.title("Customized Heatmap with Gridlines")
plt.show()

# 4. Correlation Heatmap Example
# --------------------------------

"""
- A popular use of heatmap is correlation matrices.
- Shows relationship strength between variables.
"""
tips = sns.load_dataset("tips")
corr = tips.corr(numeric_only=True)  # numeric_only avoids categorical columns
sns.heatmap(corr, cmap="viridis", annot=True, fmt=".2f")
plt.title("Correlation Heatmap (Tips Dataset)")
plt.show()


"""
1. Heatmap is most useful for pivot tables and correlation matrices.
2. annot=True makes values easy to read.
3. Always choose an appropriate colormap to avoid misleading interpretation.
4. For large datasets, avoid too many annotations (cluttered).
"""

# -----------------------------------------------------------------


"""
PAIR PLOT
---------
- Quick way to visualize pairwise relationships between multiple variables.
- Each variable is plotted against every other variable in scatterplots.
- Diagonal shows distribution (histogram/KDE).
- Useful for exploring correlations.

PAIR GRID
---------
- More flexible and customizable version of pairplot.
- Allows you to define exactly what kind of plots go on upper, lower, and diagonal parts.
- Good for advanced customization.

Dataset used: seaborn's "iris"
"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
iris = sns.load_dataset("iris")

# -> PAIR PLOT
"""
- By default, shows scatterplots between numeric variables.
- Diagonal shows histogram/KDE.
- 'hue' separates plots by category.
"""
sns.pairplot(iris, hue="species", palette="husl")
plt.suptitle("Pair Plot of Iris Dataset", y=1.02)  # y=1.02 pushes title above
plt.show()

# -> PAIR GRID
"""
- Gives you more control compared to pairplot.
- Steps:
  1. Initialize PairGrid with dataset.
  2. Map plots to upper, lower, and diagonal.
"""
g = sns.PairGrid(iris, hue="species", palette="coolwarm")

# Map plots to different sections
g.map_upper(sns.scatterplot)   # upper triangle -> scatterplot
g.map_lower(sns.kdeplot, fill=True)  # lower triangle -> density plot
g.map_diag(sns.histplot, kde=True)   # diagonal -> histogram with KDE

# Add legend
g.add_legend()
plt.suptitle("PairGrid with Custom Plots", y=1.02)
plt.show()

"""
1. pairplot is quick, but less customizable.
   - Good for quick EDA (Exploratory Data Analysis).
2. PairGrid is slower but flexible.
   - You decide which plots go where.
3. Useful parameters:
   - hue: color by category.
   - palette: set color scheme.
   - diag_kind="kde"/"hist" (for pairplot).
4. Common use: comparing distributions + relationships across all variables.
"""


# ==========================================
# 10. JOINT PLOT
# ==========================================
"""
sns.jointplot() is used to visualize the relationship between two numeric variables.
It combines a scatterplot (or other bivariate plot) with histograms or KDE plots of
the individual variables on the margins.

Main parameters:
----------------
- x, y  : numeric columns
- data  : DataFrame
- kind  : type of plot ("scatter", "kde", "hist", "hex", "reg", "resid")
- hue   : color separation by category
- height: size of the figure
- ratio : ratio of joint axis size to marginal axis size
"""
# 1. Basic Joint Plot (Scatter + Histograms)
# ---------------------------
sns.jointplot(x="total_bill", y="tip", data=tips, kind="scatter")
plt.suptitle("Joint Plot (Scatter + Histogram)", y=1.02)
plt.show()

# 2. Joint Plot with Regression Line
# ---------------------------
sns.jointplot(x="total_bill", y="tip", data=tips, kind="reg")
plt.suptitle("Joint Plot with Regression Line", y=1.02)
plt.show()

# 3. Joint Plot with KDE (Density Plot)
# ---------------------------
sns.jointplot(x="total_bill", y="tip", data=tips, kind="kde", fill=True)
plt.suptitle("Joint Plot with KDE (Density)", y=1.02)
plt.show()

# 4. Joint Plot with Hexbin
# ---------------------------
# Good for large datasets (aggregates points into hexagonal bins)
sns.jointplot(x="total_bill", y="tip", data=tips, kind="hex", color="purple")
plt.suptitle("Joint Plot with Hexbin", y=1.02)
plt.show()

# 5. Using hue (categorical separation)
# ---------------------------
sns.jointplot(x="total_bill", y="tip", data=tips, hue="sex")
plt.suptitle("Joint Plot with Hue (Sex)", y=1.02)
plt.show()

"""
1. Default kind="scatter" → scatterplot + histograms.
2. kind options:
   - "scatter" : scatterplot
   - "reg"     : regression line
   - "kde"     : density estimate
   - "hist"    : histogram
   - "hex"     : hexbin plot
   - "resid"   : residual plot
3. Use hue to separate by category (like male/female).
4. Use height to control overall figure size.
5. Use ratio to adjust the size of joint vs marginal axes.
6. plt.suptitle() is used for jointplot (not plt.title()).
"""
# ==========================================
# 11. RUG PLOT
# ==========================================
"""
- A Rug Plot is a very simple plot that draws small ticks along an axis.
- Each tick represents a data point.
- Often used alongside histograms or KDE plots to show exact data positions.

Think of it as placing a "rug" of ticks on the axis.
"""

import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset("tips")

# 1. Basic Rug Plot
# --------------------------
sns.rugplot(x=tips["total_bill"])
plt.title("Basic Rug Plot of Total Bill")
plt.show()

# 2. Rug Plot with KDE
# --------------------------
"""
- Rug plot is usually combined with KDE or histogram
  to show exact datapoints under the distribution curve.
"""
sns.kdeplot(x=tips["total_bill"], fill=True, color="skyblue")
sns.rugplot(x=tips["total_bill"], color="black")
plt.title("Rug Plot with KDE")
plt.show()

# 3. Customization
# --------------------------
"""
Parameters:
- height : length of ticks (default 0.05 of axis)
- axis   : choose "x" or "y" axis
- lw     : line width
- alpha  : transparency
"""
sns.rugplot(x=tips["total_bill"], height=0.1, color="red", lw=2, alpha=0.7)
plt.title("Customized Rug Plot")
plt.show()

"""
1. Rug plots are minimal but powerful for showing distributions.
2. Use with KDE or histograms for best effect.
3. Good for small datasets. For large datasets, rug plots may overlap heavily.
4. You can place rug ticks on either 'x' or 'y' axis.
"""


# ==========================
# 12. Customization
# ==========================

# Changing color palette
sns.set_palette("pastel")
sns.boxplot(x="day", y="tip", data=tips)
plt.title("Box Plot with Pastel Palette")
plt.show()

# Adding hue (categorical separation)
sns.barplot(x="day", y="total_bill", hue="sex", data=tips)
plt.title("Bar Plot with Hue (Sex)")
plt.show()

"""
=================================================
QUICK COMPARISON: MATPLOTLIB vs SEABORN
=================================================
Matplotlib:
- Low-level, flexible but verbose.
- Example: plt.scatter(x, y)

Seaborn:
- High-level, simpler syntax.
- Example: sns.scatterplot(x="col1", y="col2", data=df)
=================================================
"""


# ========================================== #
#       SEABORN: STYLING AND THEMES          #
# ========================================== #
"""
Seaborn allows you to customize the appearance of plots using:
1. Styles (background, grid)
2. Contexts (scale of plot elements)
3. Palettes (colors)
4. Matplotlib customization (titles, labels, figure size)
"""

import seaborn as sns
import matplotlib.pyplot as plt

# ==========================
# 1. Setting Styles
# ==========================
# sns.set_style() changes background and grid
# Options:
# - "darkgrid" : dark grid background (default)
# - "whitegrid" : white background with grid
# - "dark"     : dark background, no grid
# - "white"    : white background, no grid
# - "ticks"    : white background with ticks on axes

sns.set_style("whitegrid")  # Example: set style to whitegrid

# Example plot to see style
tips = sns.load_dataset("tips")
sns.scatterplot(x="total_bill", y="tip", data=tips)
plt.title("Scatter Plot with Whitegrid Style")
plt.show()

# ==========================
# 2. Setting Contexts
# ==========================
# Context adjusts the scale of plot elements (labels, lines, points)
# Options:
# - "paper"   : smallest elements
# - "notebook": default size
# - "talk"    : larger, for presentations
# - "poster"  : largest, for posters

sns.set_context("talk")  # Make plot elements larger
sns.scatterplot(x="total_bill", y="tip", data=tips)
plt.title("Scatter Plot with 'Talk' Context")
plt.show()

# ==========================
# 3. Changing Color Palettes
# ==========================
"""
You can use built-in palettes, create custom palettes, or even generate colors from a colormap.
"""


#  Built-in Palettes
# -------------------------
# Common built-in palettes:
# - deep, muted, bright, pastel, dark, colorblind

# Example: Using the 'pastel' palette
sns.set_palette("pastel")
tips = sns.load_dataset("tips")

sns.barplot(x="day", y="total_bill", data=tips)
plt.title("Bar Plot with Pastel Palette")
plt.show()


#  Cubehelix Palette
# -----------------------------
# Generates sequential colors that are perceptually uniform
sns.set_palette(sns.cubehelix_palette(start=0, rot=0.4, dark=0.3, light=0.8, n_colors=6))
sns.barplot(x="day", y="tip", data=tips)
plt.title("Bar Plot with Cubehelix Palette")
plt.show()

#  Color Brewer Palettes
# -----------------------------
# Uses palettes from the ColorBrewer project
# Options: 'Blues', 'BuGn', 'GnBu', 'OrRd', 'PuBu', etc.
sns.set_palette(sns.color_palette("Set2"))  # Example with qualitative palette
sns.countplot(x="day", data=tips)
plt.title("Count Plot with Set2 Palette")
plt.show()


#  Custom Palettes
# -----------------------------

# You can define your own list of colors
custom_colors = ["#FF5733", "#33FF57", "#3357FF", "#F3FF33", "#FF33F6"]
sns.set_palette(custom_colors)

sns.barplot(x="day", y="total_bill", data=tips)
plt.title("Bar Plot with Custom Colors")
plt.show()

#  Palettes in Individual Plots
# -------------------------------------
# You can override global palette per plot using 'palette' argument
sns.barplot(x="day", y="total_bill", data=tips, palette="coolwarm")
plt.title("Bar Plot with Coolwarm Palette (Plot-specific)")
plt.show()

"""
1. Use sns.set_palette() to set a global palette for all plots.
2. Use the 'palette' parameter inside a plotting function to override the global palette.
3. Built-in palettes include: deep, muted, bright, pastel, dark, colorblind.
4. You can generate sequential palettes with cubehelix_palette or diverging palettes with diverging_palette.
5. For qualitative datasets (categories), use Color Brewer palettes like Set1, Set2, Pastel1.
"""

# sns.set_palette() changes colors of plots
# Common palettes: deep, muted, bright, pastel, dark, colorblind
sns.set_palette("pastel")  # Example: pastel color palette

sns.barplot(x="day", y="total_bill", data=tips)
plt.title("Bar Plot with Pastel Palette")
plt.show()

# ==========================
# 4. Combining Style, Context, and Palette
# ==========================
sns.set_style("ticks")     # Background style
sns.set_context("poster")  # Scale of elements
sns.set_palette("dark")    # Color palette

sns.boxplot(x="day", y="tip", data=tips)
plt.title("Box Plot with Combined Styling")
plt.show()

# ==========================
# 5. Additional Customizations
# ==========================
# Figure size using matplotlib
plt.figure(figsize=(10,5))  # width=10, height=5
sns.histplot(tips["total_bill"], kde=True)
plt.title("Histogram with Custom Figure Size")
plt.show()

# Remove top and right spines (borders)
sns.despine()  # Useful for clean aesthetics

"""
========================
Notes:
========================
1. Use sns.set_style() for background/grid control.
2. Use sns.set_context() for element scaling.
3. Use sns.set_palette() to change colors.
4. Use sns.despine() to remove unnecessary borders.
5. Figure size, titles, and labels are still controlled with matplotlib (plt.figure(), plt.title(), plt.xlabel(), plt.ylabel()).
"""

print("----- SEABORN COMPLETED ----")