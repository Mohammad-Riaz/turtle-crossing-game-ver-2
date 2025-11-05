import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
scoreboard = Scoreboard()
cars = []
for _ in range(20):
    new_car = CarManager()
    cars.append(new_car)

screen.listen()
screen.onkeypress(fun=player.move_up, key="Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    # Detect finish line
    if player.ycor() > 280:
        player.reset_position()
        scoreboard.level_up()
        for car in cars:
            car.increase_speed()

            # Moving the cars
    for car in cars:
        car.move_car()
        if car.out_of_bounds():
            car.reset_position()

            # Detect Collision with cars
    for car in cars:
        if player.distance(car) <= 20:
            scoreboard.game_over()
            game_is_on = False

screen.exitonclick()