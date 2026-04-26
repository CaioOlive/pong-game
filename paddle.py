from turtle import Turtle
STEP = 20

class Paddle(Turtle):
    def __init__(self, coord):
        super().__init__()
        self.coord = coord
        self.shape("square")
        self.color("white")
        self.penup()
        self.turtlesize(5, 1, 0)
        self.goto(self.coord)

    def go_up(self):
        new_y = self.ycor() + STEP
        self.goto(x=self.coord[0], y=new_y)

    def go_down(self):
        new_y = self.ycor() - STEP
        self.goto(x=self.coord[0], y=new_y)

