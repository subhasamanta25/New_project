import turtle
import colorsys
import time
import random

def draw_live_luminous_art():

    # ---------------- SCREEN ----------------
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.title("✨ Live Luminous Art ✨")
    screen.setup(width=600, height=600)

    # ---------------- MAIN TURTLE ----------------
    t = turtle.Turtle()
    t.speed(0)
    t.width(2)
    t.hideturtle()

    # ---------------- EMOJI TURTLE ----------------
    emoji_t = turtle.Turtle()
    emoji_t.speed(0)
    emoji_t.hideturtle()

    turtle.tracer(0)

    emojis = ["😎"]

    while True:

        hue = 0
        i = 0

        # ---------------- LIVE LUMINOUS DRAW ----------------
        while i < 500:

            color = colorsys.hsv_to_rgb(hue, 1, 1)
            t.pencolor(color)

            hue += 0.003

            if hue > 1:
                hue = 0

            # Spiral neon art
            t.forward(i * 0.5)
            t.right(91)

            # Glow effect
            t.circle(i * 0.08)

            i += 1

            turtle.update()

        # ---------------- BIG CENTER EMOJI EFFECT ----------------
        emoji = random.choice(emojis)

        for size in range(50, 180, 4):

            emoji_t.clear()

            # Avoid dark/black colors
            bright_hue = random.random()
            color = colorsys.hsv_to_rgb(bright_hue, 1, 1)

            emoji_t.color(color)

            emoji_t.penup()

            # Perfect center
            emoji_t.goto(0, -80)

            emoji_t.write(
                emoji,
                align="center",
                font=("Arial", size, "bold")
            )

            turtle.update()
            time.sleep(0.03)

        # ---------------- FINAL BRIGHT EMOJI ----------------
        emoji_t.clear()

        # Final emoji always white
        emoji_t.color("white")

        emoji_t.goto(0, -80)

        emoji_t.write(
            emoji,
            align="center",
            font=("Arial", 180, "bold")
        )

        turtle.update()

        # Hold emoji
        time.sleep(2)

        # ---------------- REFRESH SCREEN ----------------
        t.clear()
        emoji_t.clear()

        t.penup()
        t.goto(0, 0)
        t.setheading(0)
        t.pendown()

# ---------------- RUN ----------------
draw_live_luminous_art()