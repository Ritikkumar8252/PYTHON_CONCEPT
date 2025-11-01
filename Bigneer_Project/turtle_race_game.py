import turtle
import random

# 🎨 Set up the drawing window (canvas)
screen = turtle.Screen()
screen.setup(width=500, height=400)
screen.bgcolor("pink")
screen.title("E-Sketch project")

# 💬 Ask user to bet
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color:")

# 🐢 Create turtles
turtle_colors = ['red', 'yellow', 'blue', 'black', 'green']
all_turtle = []

for i in range(5):
    t = turtle.Turtle()
    t.shape("turtle")
    t.color(turtle_colors[i])
    t.penup()
    t.goto(x=-230, y=-150 + i * 75)
    all_turtle.append(t)  # ✅ Add turtle to list

# 🏁 Start the race
race_on = True
while race_on:
    for t in all_turtle:
        distance = random.randint(0, 10)
        t.forward(distance)

        if t.xcor() > 230:  # ✅ Finish line check
            winning_color = t.pencolor()
            print(f"{winning_color} turtle won the race!")
            if user_bet == winning_color:
                print("🎉 You won the bet!")
            else:
                print("❌ You lost the bet!")
            race_on = False  # ✅ End race
            break

turtle.done()
