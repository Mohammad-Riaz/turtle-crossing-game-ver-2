from turtle import Turtle
from random import choice, randint

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("square")
        self.turtlesize(stretch_len=2)
        self.color(choice(COLORS))
        self.setheading(180)
        self.penup()
        self.move_distance = STARTING_MOVE_DISTANCE
        self.reset_position()

    def move_car(self):
        self.forward(self.move_distance)

    def out_of_bounds(self):
        return self.xcor() < -340

    def reset_position(self):
        random_x = randint(300, 900)
        random_y = randint(-220, 220)
        self.goto(random_x, random_y)

    def increase_speed(self):
        self.move_distance += MOVE_INCREMENT