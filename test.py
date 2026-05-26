import turtle
import math

screen=turtle.Screen()
screen.setup(800,600)
screen.bgcolor("black")
screen.title("❤️ Romantic Heart Animation ❤️")

screen.tracer(0)

#--------------------TURTLE SETUP---------------------
t=turtle.Turtle()
#t.color("white")
t.speed(0)
t.hideturtle()
t.width(2)

#--------------------HEART FUNCTIONS---------------------
def heart(scale,color):
    t.color(color)
    t.begin_fill()
    
    for i in range(360):
        x=scale*16*math.sin(math.radians(i))**3 
        y=scale*(
            13*math.cos(math.radians(i))
            -5* math.cos(2*math.radians(i))
            -2* math.cos(3*math.radians(i))
            -math.cos(4*math.radians(i))    
        )
        t.goto(x,y)

    t.end_fill()

t.penup()
t.goto(-100,0)
t.pendown()
#heart(2,"red")

for s in range(18,13,-1):
    t.penup()
    t.goto(0 ,-s*10)
    t.pendown()
    heart(s,"red")
    t.width(2)

t.penup()
t.goto(0,-100)
t.pendown()
heart(14,"pink")
t.width(2)

t.penup()
t.goto(0,-100)
t.color("white")
t.write(
    "I Love You ❤️",
    align="center",
    font=("segoe ui", 30, "bold")
)

turtle.done()