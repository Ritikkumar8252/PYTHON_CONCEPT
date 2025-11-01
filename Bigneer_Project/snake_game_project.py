import turtle
import time
import random
import os

# 🗂️ Load high score from file (create file if not exists)
if not os.path.exists("high_score.txt"):
    with open("high_score.txt", "w") as f:
        f.write("0")

with open("high_score.txt", "r") as f:
    high_score = int(f.read())

# 🎯 Setup the game window
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

# 🐍 Snake starting positions
starting_positions = [(0, 0), (-20, 0), (-40, 0)]
segments = []

for pos in starting_positions:
    seg = turtle.Turtle(shape="circle")
    seg.color("white")
    seg.penup()
    seg.goto(pos)
    segments.append(seg)

# 🍎 Food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.speed("fastest")
food.goto(random.randint(-14, 14) * 20, random.randint(-14, 14) * 20)

# 🧭 Snake starts in 'stop' direction
direction = "stop"

# ⌨️ Movement functions
def go_up():
    global direction
    if direction != "down":
        direction = "up"

def go_down():
    global direction
    if direction != "up":
        direction = "down"

def go_left():
    global direction
    if direction != "right":
        direction = "left"

def go_right():
    global direction
    if direction != "left":
        direction = "right"

# 🕹️ Key bindings
screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

# 🧮 Scoreboard
score = 0
score_display = turtle.Turtle()
score_display.color("white")
score_display.penup()
score_display.hideturtle()
score_display.goto(0, 260)
score_display.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Arial", 20, "normal"))

# 🚶 Snake movement
def move():
    for i in range(len(segments) - 1, 0, -1):
        new_x = segments[i - 1].xcor()
        new_y = segments[i - 1].ycor()
        segments[i].goto(new_x, new_y)

    if direction == "up":
        segments[0].sety(segments[0].ycor() + 20)
    if direction == "down":
        segments[0].sety(segments[0].ycor() - 20)
    if direction == "left":
        segments[0].setx(segments[0].xcor() - 20)
    if direction == "right":
        segments[0].setx(segments[0].xcor() + 20)

# 🔄 Reset game function
def reset_game():
    global score, direction
    score = 0
    direction = "stop"

    score_display.clear()
    score_display.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Arial", 20, "normal"))

    # Move old segments off-screen
    for seg in segments:
        seg.goto(1000, 1000)
    segments.clear()

    # Create new starting snake
    for pos in starting_positions:
        seg = turtle.Turtle(shape="circle")
        seg.color("white")
        seg.penup()
        seg.goto(pos)
        segments.append(seg)

# 🎮 Main game loop with graceful exit
try:
    while True:
        screen.update()
        time.sleep(0.1)
        move()

        # 🍎 Collision with food
        if segments[0].distance(food) < 15:
            food.goto(random.randint(-14, 14) * 20, random.randint(-14, 14) * 20)

            new_seg = turtle.Turtle("circle")
            new_seg.color("white")
            new_seg.penup()
            segments.append(new_seg)

            score += 1
            if score > high_score:
                high_score = score
                with open("high_score.txt", "w") as f:
                    f.write(str(high_score))

            score_display.clear()
            score_display.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Arial", 20, "normal"))

        # 💥 Collision with wall
        head_x = segments[0].xcor()
        head_y = segments[0].ycor()
        if head_x > 290 or head_x < -290 or head_y > 290 or head_y < -290:
            reset_game()

        # 💥 Collision with self (after start)
        if len(segments) > 3 and direction != "stop":
            for segment in segments[1:]:
                if segments[0].distance(segment) < 15:
                    reset_game()

except turtle.Terminator:
    print("Game closed gracefully.")

