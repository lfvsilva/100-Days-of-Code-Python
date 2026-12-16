from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self, start_x=320, start_y=0):
        super().__init__()
        self.shape("square")
        self.color(random.choice(COLORS))
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.penup()
        self.goto(start_x, start_y)
        self.move_distance = STARTING_MOVE_DISTANCE

    def move(self):
        new_x = self.xcor() - self.move_distance
        self.goto(new_x, self.ycor())

    def car_reset(self):
        self.goto(random.randrange(320, 500), random.randrange(-250, 280))

    def increase_speed(self):
        self.move_distance += MOVE_INCREMENT