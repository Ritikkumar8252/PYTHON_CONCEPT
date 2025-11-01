"""
🐢 Turtle Module in Python - Complete Guide with Comments

📌 What is turtle?
- The `turtle` module in Python is a built-in graphics library that introduces programming concepts
  through visual feedback. It simulates a "turtle" moving on the screen, drawing lines as it goes.

📌 Why use turtle?
- Great for beginners to understand:
    → Loops
    → Functions
    → Coordinates
    → Geometry
    → Animation and basic graphics

# ✅ Turtle is a built-in Python module used for basic graphics and drawing.
# ✅ It uses a virtual pen (turtle) to draw shapes, patterns, etc.
# ✅ Often used for educational purposes and to learn programming visually.


📌 How it works?
- You create a "screen" and a "turtle" object.
- The turtle moves around the screen drawing based on commands like forward, left, right, etc.
"""

# ==================== PYTHON MODULE IMPORT METHODS SUMMARY ====================

# 📦 1. BASIC IMPORT:
# Use this when you're not calling module classes/functions too often.
# Syntax:
import turtle
tim = turtle.Turtle()   # Must use full module name every time

# 📦 2. FROM MODULE IMPORT CLASS/FUNCTION:
# Useful when you're using one class/function from a module many times.
# Syntax:
from turtle import Turtle
tim = Turtle()          # No need to write turtle.Turtle()

# 📦 3. FROM MODULE IMPORT * (IMPORT ALL):
# Imports everything from a module. Avoid using this – it creates confusion 
# about where functions/classes are coming from.
# Syntax:
from turtle import *    # You can now write forward(100), circle(50), etc.
# ❌ Not recommended in real-world coding due to lack of clarity.

# 📦 4. IMPORT WITH ALIAS (AS):
# Used to shorten long module names or improve readability.
# Syntax:
import turtle as t
tim = t.Turtle()        # Same as turtle.Turtle() but shorter

# ✅ Best Practices:
# ✔ Use `import module` when using only a few functions.
# ✔ Use `from module import item` if using that item frequently.
# ❌ Avoid `from module import *` to keep code clear and maintainable.

# ==================== STANDARD MODULE VS EXTERNAL MODULE ====================

# 🐍 Standard Library Modules:
# ✅ These come bundled with Python (e.g., turtle, math, random, tkinter).
# ✅ You can import them directly without installing.

# 🌍 External Modules (e.g., heroes, numpy, pandas):
# ❌ Not available by default.
# ✅ Must be installed using pip or an IDE (like PyCharm).
# pip install heroes

# 📁 Virtual Environments (.venv):
# 🔹 Each project gets its own environment.
# 🔹 Prevents version conflicts between projects.
# 🔹 Keeps external modules installed only where needed.

# ✅ PyCharm or pip manages virtual environments.
# ⚠ Be careful not to install packages globally if using multiple projects.

# 🧊 Virtual environments help:
# 🔸 Freeze project setup (Python version + installed modules)
# 🔸 Ensure code runs the same way in the future

# 🎓 Why this matters:
# - Keeps projects clean and organized
# - Avoids bugs due to version mismatches
# - Promotes better coding practices

# ==================== END OF SUMMARY ====================


# 🔰 Importing the turtle module
import turtle

#  In place of 'import turtle'  we use  :-- from turtle  import Turtle
# from (its a keyword) turtle( its midule name) import( its also a keyword) Turtle(thing in module)
#    after this we not need to write every time turtle.turtle

# 🖥️ Screen setup
screen = turtle.Screen()              # Create a screen
screen.bgcolor("black")               # Background color
screen.title("Turtle Module Complete Guide")  # Window title

# 🐢 Creating a turtle object
t = turtle.Turtle()               # Create turtle object
t.shape("turtle")                 # Change shape: "arrow", "turtle", "circle", etc.
t.color("cyan")                   # Pen color
t.pensize(2)                      # Pen thickness
t.speed(5)                        # Speed: 1 (slow) to 10 (fast), 0 (instant)

# ✏️ Basic Turtle Commands
t.forward(100)                    # Move forward 100 units
t.right(90)                       # Turn right 90 degrees
t.backward(50)                    # Move backward 50 units
t.left(90)                        # Turn left 90 degrees

# ✨ Positioning
t.penup()                         # Lift the pen - no drawing while moving
t.goto(-50, 100)                  # Move to (x=-50, y=100)
t.pendown()                       # Put the pen down - resumes drawing
# ==================== TURTLE: setheading(angle) ====================
# 📌 setheading(angle) or seth(angle) is used to set the turtle's direction.
# 📍 The angle is measured in degrees (0° is east/right direction).
# 🧭 It rotates the turtle's **head**, not its position.

# ➤ Direction Reference:
#   0   → East (Right)
#   90  → North (Up)
#   180 → West (Left)
#   270 → South (Down)

# 📦 Example:
import turtle

t = turtle.Turtle()

t.forward(100)         # Move forward to draw
t.setheading(90)       # Turn turtle to face north (upward)
t.forward(100)         # Now move upward
t.setheading(180)      # Face west (left)
t.forward(100)
t.setheading(270)      # Face south (down)
t.forward(100)

# ✅ You can also use: t.seth(90) → short form of setheading()

# 🧠 Tip: This is great for drawing squares, polygons, or navigating precisely!
# 🛑 Finish with:
turtle.done()
# ================================================================


# 🔵 Drawing a circle
t.color("yellow")
t.circle(50)                      # Draw a circle of radius 50

# 🖌️ Filling shapes
t.color("red", "orange")          # Pen color = red, Fill color = orange
t.begin_fill()                    # Start filling
for _ in range(4):                # Draw filled square
    t.forward(100)
    t.left(90)
t.end_fill()                      # End filling

# 🌟 Drawing a star (example of using angles)
t.penup()
t.goto(100, -100)
t.pendown()
t.color("white")
for i in range(5):
    t.forward(100)
    t.right(144)                 # External angle for 5-pointed star

# 🧹 Utility functions
# t.clear()                      # Clears the drawing
# t.reset()                      # Clears drawing and resets turtle position
# t.hideturtle()                # Hide the turtle icon
# t.showturtle()                # Show the turtle icon again

# 🔄 Using loops and functions for patterns
# You can create flowers, spirals, or mandalas using loops

# 📌 Example: Spiral pattern
t.penup()
t.goto(0, 0)
t.pendown()
t.color("lime")
for i in range(50):
    t.forward(i * 5)
    t.left(45)

# 🛑 Keep the window open
turtle.done()  # OR use: wn.mainloop()

# 📝 Revision Tips:
# - Practice drawing geometric shapes: square, triangle, hexagon.
# - Use `begin_fill()` and `end_fill()` to create colored patterns.
# - Try combining loops with angles to make spirographs.
# - Use `random` module to make colorful art!
# - Challenge: Create a clock, flower, or your name using turtle graphics.




# ----------------------------------------------
#  How to  extract RGB value from image
# ----------------------------------------------



"""
📚 Summary of Useful Turtle Methods:

1. Movement:
   - forward(x), backward(x)
   - left(angle), right(angle)

2. Pen Control:
   - penup(), pendown()
   - pensize(n), color(pen_color, fill_color)

3. Shapes & Drawing:
   - circle(radius), dot(size, color)
   - begin_fill(), end_fill()

4. Positioning:
   - goto(x, y), setx(x), sety(y)
   - setheading(angle), home()

5. Speed:
   - speed(n): 1-10 or 0 (fastest)

6. Others:
   - hideturtle(), showturtle()
   - clear(), reset(), done()

👨‍💻 For advanced visuals: Combine with loops, random module, and recursion!
"""



"""
📘 TURTLE MODULE — DOCSTRING EXPLANATION

🧠 Purpose:
The `turtle` module in Python provides a simple way to create graphics and drawings using a virtual "turtle" that moves on the screen.

🛠️ Commonly Used Functions and What They Do:
"""

# -----------------------------------------------
# 🐢 Turtle Object Creation
t = turtle.Turtle()
"""
Creates a turtle object named `t` that you can control.
Each turtle can move, turn, draw, and more.
"""

# -----------------------------------------------
# 🐚 Shape
t.shape("turtle")
"""
Sets the visual shape of the turtle.
Options: "turtle", "arrow", "circle", "square", "triangle", "classic"
"""

# -----------------------------------------------
# 🖌️ Pen Color
t.color("blue")
"""
Sets the color of the turtle's pen (line).
You can use color names like "red", "green", or RGB values using tuple (R,G,B).
"""

# -----------------------------------------------
# 🎨 Fill Color (used with begin_fill and end_fill)
t.fillcolor("yellow")
"""
Sets the color used to fill shapes.
Use it with `begin_fill()` and `end_fill()`.
"""

# -----------------------------------------------
# 📏 Pen Thickness
t.pensize(3)  # or t.width(3)
"""
Sets the width of the lines drawn by the turtle.
"""

# -----------------------------------------------
# 🏎️ Speed
t.speed(5)
"""
Sets turtle drawing speed (range: 0 to 10).
0: Fastest
1-10: Slow to fast
"""

# -----------------------------------------------
# ✏️ Pen Up / Down
t.penup()     # or t.up()
"""
Lifts the pen so the turtle moves without drawing.
Useful for repositioning without drawing lines.
"""

t.pendown()   # or t.down()
"""
Lowers the pen so the turtle resumes drawing.
"""

# -----------------------------------------------
# 🔃 Movement
t.forward(100)
"""
Moves the turtle forward by the given number of pixels.
"""

t.backward(50)
"""
Moves the turtle backward by the given number of pixels.
"""

t.left(90)
"""
Rotates the turtle counterclockwise by 90 degrees.
"""

t.right(45)
"""
Rotates the turtle clockwise by 45 degrees.
"""

# -----------------------------------------------
# 📍 Positioning
t.goto(x=100, y=150)
"""
Moves turtle to a specific coordinate (x, y).
Useful for placing turtle at exact locations.
"""

t.setx(50)
"""
Sets the turtle’s x-coordinate to 50 (y remains the same).
"""

t.sety(-100)
"""
Sets the turtle’s y-coordinate to -100 (x remains the same).
"""

t.setheading(0)
"""
Sets the turtle’s direction in degrees.
0 = east (right), 90 = north (up), 180 = west (left), 270 = south (down)
"""

t.home()
"""
Moves the turtle to the origin (0,0) and faces it east.
"""

# -----------------------------------------------
# 📏 Position Info
t.position()
"""
Returns the current (x, y) coordinate of the turtle.
"""

t.heading()
"""
Returns the current heading (angle) of the turtle.
"""

# -----------------------------------------------
# 🧹 Clear & Reset
t.clear()
"""
Clears all drawings made by the turtle, but the turtle stays in the same position.
"""

t.reset()
"""
Clears drawing and resets turtle to the center with default settings.
"""

t.hideturtle()
"""
Hides the turtle icon (but it still draws).
"""

t.showturtle()
"""
Makes the turtle icon visible again.
"""

# -----------------------------------------------
# 🖼️ Fill Shapes
t.begin_fill()
"""
Begins filling the shape drawn after this call.
"""

t.end_fill()
"""
Ends the fill and fills the enclosed shape with the previously set fill color.
"""

# -----------------------------------------------
# 🧭 Orientation and Coordinates
t.xcor()
"""
Returns the current x-coordinate of the turtle.
"""

t.ycor()
"""
Returns the current y-coordinate of the turtle.
"""
x=y =10
t.towards(x, y)
"""
Returns the angle between the turtle and the given (x, y) point.
"""

t.distance(x, y)
"""
Returns the distance from the turtle to the given (x, y) point.
"""

# -----------------------------------------------
# 📺 Screen Controls
screen = turtle.Screen()
"""
Creates the main drawing window (canvas) to control properties like title, background color, size, etc.
"""

screen.bgcolor("lightblue")
"""
Sets the background color of the screen.
"""

screen.title("My Turtle Program")
"""
Sets the title of the turtle graphics window.
"""

screen.setup(width=600, height=400)
"""
Sets the size of the turtle graphics window in pixels.
"""

# -----------------------------------------------
# 🎮 Event Handling
screen.listen()
"""
Tells the program to start listening for keyboard input.
"""

screen.onkey(fun=t.forward, key="Up")
"""
Binds the "Up" arrow key to the turtle’s forward motion.
"""

screen.textinput(title="Title", prompt="Enter your name:")
"""
Opens a dialog box asking for user input.
"""

# -----------------------------------------------
# 🚪 Window Management
turtle.done()
"""
Ends the turtle graphics program (needed to keep window open).
"""

turtle.bye()
"""
Closes the turtle graphics window.
"""

# -----------------------------------------------
# ✅ Final Note
"""
These are the most commonly used turtle functions.
They help you build games, animations, art, and simulations.

Try combining these in creative ways!
"""
