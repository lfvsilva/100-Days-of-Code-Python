###This code will not work in repl.it as there is no access to the colorgram package here.###
##We talk about this in the video tutorials##
import colorgram
from turtle import Turtle, Screen
import random
import math

rgb_colors = []
colors = colorgram.extract('Intermediate/Day 18/image.jpg', 30)
for color in colors:
    rgb_colors.append((color.rgb.r, color.rgb.g, color.rgb.b))

timmy = Turtle()
timmy.pensize(2)
timmy.speed("fastest")
screen = Screen()
screen.colormode(255)

DOT_SIZE = 20
DOT_SPACING = 50

def starting_position(widht, height):
    
    timmy.setheading(math.degrees(math.atan(height/widht)) +180)
    timmy.up()
    foward = ((math.sqrt(widht**2 + height**2))/2)*50
    timmy.forward(((math.sqrt(widht**2 + height**2))/2)*50)
    timmy.down()
    timmy.setheading(0)
    start_x = timmy.pos()
    return start_x

def hirst_painting(widht, height):
    start_x = starting_position(widht=widht, height=height)
    for i in range(height):
        for i in range(widht):
            timmy.dot(20, random.choice(rgb_colors))
            timmy.up()
            timmy.forward(50)
            timmy.down()
        timmy.up()
        timmy.goto(start_x[0], timmy.pos()[1] + 50)
        timmy.down()

print(screen.screensize())
hirst_painting(15, 15)

screen.exitonclick()