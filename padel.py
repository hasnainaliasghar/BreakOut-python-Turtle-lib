from turtle import Turtle
Position = [(0,-300)]
class Padel(Turtle):
    def __init__(self,position):
        super().__init__()
        self.penup()
        self.goto(position)
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=5)

    def go_left(self):
        if(self.xcor() > -310):
            new_x = self.xcor() - 10
            self.goto(new_x, self.ycor())

    def go_right(self):
        if(self.xcor() < 310):
            new_x = self.xcor() + 10
            self.goto(new_x, self.ycor())