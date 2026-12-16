import time
import random
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)


player = Player()
cars = []
for i in range(20):
    cars.append(CarManager(start_x= random.randrange(-300, 800),start_y=random.randrange(-250, 280)))
scoreboard = Scoreboard()


screen.listen()
screen.onkeypress(key="Up", fun=player.go_up)


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    # Check if the Turtle reached the top of the screen
    if(player.ycor() > 280):
        player.reset_position()
        scoreboard.increase_level()
        for car in cars:
            car.increase_speed()

    for car in cars:
        car.move()
        if(car.xcor() < -350):
            car.car_reset()
        if(player.distance(car) < 20):
            game_is_on = False
            scoreboard.game_over()


screen.exitonclick()
    

