from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self, shape = "turtle", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.penup()
        self.setheading(90)
        self.goto(STARTING_POSITION)
        

    def go_up(self):
        self.goto(self.xcor(), self.ycor() + MOVE_DISTANCE)    

    def reset_position(self):
        self.goto(STARTING_POSITION)