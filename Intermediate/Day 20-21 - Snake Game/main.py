from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time



screen = Screen()
print(screen.screensize())
screen.setup(width=600, height=600)
print(screen.screensize())
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()

screen.onkey(key="Up", fun=snake.up)
screen.onkey(key="Down", fun=snake.down)
screen.onkey(key="Left", fun=snake.left)
screen.onkey(key="Right", fun=snake.right)



screen.update()
game_is_running = True
while game_is_running:
    screen.update()
    time.sleep(0.1)

    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.increase_length()
        scoreboard.increase_score()

    # Detect collision with wall
    if (snake.head.xcor() > screen.window_width()/2 - 10 or \
        snake.head.xcor() < -screen.window_width()/2 + 10 or \
        snake.head.ycor() > screen.window_height()/2 - 10 or \
        snake.head.ycor() < -screen.window_height()/2 + 10):

        game_is_running = False
        scoreboard.game_over()

    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_running = False
            scoreboard.game_over()

screen.exitonclick()