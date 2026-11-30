from turtle import Turtle, Screen
import random

tim = Turtle()
screen = Screen()
screen.setup(width=500, height=400)
user_turtle = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

racers = []

def forward(turtle):
    turtle.forward(random.randint(0, 10))

for i in range(6):
    turtle = Turtle(shape="turtle")
    turtle.penup()
    turtle.color(colors[i])
    turtle.goto(x=-230, y=-130 + (i*50))
    racers.append(turtle)

if user_turtle:
    is_race_on = True

while is_race_on:
    for turtle in racers:
        if turtle.xcor() >= 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_turtle:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
    forward(random.choice(racers))

screen.exitonclick()