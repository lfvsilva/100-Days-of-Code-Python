from turtle import Screen
from padle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)

right_paddle = Paddle(position=(350, 0))
left_paddle = Paddle(position=(-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()

screen.onkey(key="Up", fun=right_paddle.go_up)
screen.onkey(key="Down", fun=right_paddle.go_down)
screen.onkey(key="w", fun=left_paddle.go_up)
screen.onkey(key="s", fun=left_paddle.go_down)


screen.update()
game_is_running = True
while game_is_running:

    screen.update()
    time.sleep(ball.move_speed)

    ball.move()

    if(ball.distance(right_paddle) < 50 and ball.xcor() > 320) or \
            (ball.distance(left_paddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()

    if(ball.ycor() > screen.window_height()/2 - 30 or \
            ball.ycor() < -screen.window_height()/2 + 30):
        ball.bounce_y()

    if (ball.xcor() > screen.window_width()/2 - 10 or \
            ball.xcor() < -screen.window_width()/2 + 10):

        if ball.xcor() > 0:
            scoreboard.increase_left_score()
        else:
            scoreboard.increase_right_score()

        ball.reset_position() 
    

screen.exitonclick()
