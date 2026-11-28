from turtle import Turtle, Screen
import random

colors = ["red", "blue", "green", "cyan", "magenta", "gold", "tomato", "turquoise", "violet", "lime green"]
angles = [0, 90, 180, 270]

timmy = Turtle()
timmy.pensize(2)
timmy.speed("fastest")

def choose_direction():
    timmy.right(random.choice(angles))

def choose_color():
    timmy.pencolor(random.choice([x for x in colors if x != timmy.pencolor()]))

def randon_path():
    for i in range(300):
        choose_color()
        choose_direction()
        timmy.forward(20)

def draw_spinograph(size_of_gap):
    for i in range(int(360/size_of_gap)):
        choose_color()
        timmy.circle(100)
        timmy.setheading(timmy.heading() + size_of_gap)

# randon_path()

draw_spinograph(3)


    







screen = Screen()
screen.exitonclick()