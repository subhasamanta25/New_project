import turtle
import math
import time

# ---------------- SCREEN SETUP ----------------
screen = turtle.Screen()
screen.setup(900, 700)
screen.bgcolor("black")
screen.title("❤️ Romantic Heart Animation ❤️")

screen.tracer(0)

# ---------------- TURTLE SETUP ----------------
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.width(2)

# ---------------- HEART FUNCTION ----------------
def heart(scale, color):
    t.color(color)
    t.begin_fill()

    for i in range(360):
        x = scale * 16 * math.sin(math.radians(i)) ** 3
        y = scale * (
            13 * math.cos(math.radians(i))
            - 5 * math.cos(2 * math.radians(i))
            - 2 * math.cos(3 * math.radians(i))
            - math.cos(4 * math.radians(i))
        )

        t.goto(x, y)

    t.end_fill()


# ---------------- STARS BACKGROUND ----------------
star = turtle.Turtle()
star.hideturtle()
star.speed(0)
star.color("white")

import random

for _ in range(80):
    x = random.randint(-430, 430)
    y = random.randint(-330, 330)

    star.penup()
    star.goto(x, y)
    star.dot(random.randint(2, 5))

# ---------------- GLOWING HEART ANIMATION ----------------
colors = [
    "darkred",
    "red",
    "tomato",
    "orangered",
    "deeppink",
    "hotpink",
    "pink"
]

for s in range(18, 11, -1):

    t.clear()

    # redraw stars
    for _ in range(40):
        x = random.randint(-430, 430)
        y = random.randint(-330, 330)

        star.penup()
        star.goto(x, y)
        star.dot(random.randint(2, 5))

    color = random.choice(colors)

    t.penup()
    t.goto(0, -s * 10)
    t.pendown()

    heart(s, color)

    # Romantic Text
    t.penup()
    t.goto(0, -250)
    t.color("white")

    t.write(
        "I Love You ❤️",
        align="center",
        font=("Segoe UI", 32, "bold")
    )

    # Small message
    t.goto(0, -300)

    t.write(
        "Forever & Always 💖",
        align="center",
        font=("Arial", 18, "italic")
    )

    screen.update()
    time.sleep(0.4)

# ---------------- FLOATING HEARTS ----------------
mini = turtle.Turtle()
mini.speed(0)
mini.hideturtle()

for i in range(25):

    mini.penup()

    x = random.randint(-400, 400)
    y = random.randint(-250, 250)

    mini.goto(x, y)

    mini.color(random.choice(colors))
    mini.write(
        "❤️",
        align="center",
        font=("Arial", random.randint(12, 28), "bold")
    )

screen.update()

# ---------------- CLICK TO EXIT ----------------
screen.exitonclick()