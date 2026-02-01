from turtle import Turtle
import random

COLORS = [
    "orange","yellow","green",
    "blue","violet","purple","sienna",
    "coral","mint cream","rosy brown",
    "lemon chiffon","pale violet red",
    ]


class Block(Turtle):
    def __init__(self,pos_x,pos_y):
        super().__init__()
        self.penup()
        self.shape("square")
        self.speed("fastest")
        self.color(random.choice(COLORS))
        self.shapesize(stretch_wid=2,stretch_len=5)
        self.goto(pos_x,pos_y)

    def eliminate(self):
        self.goto(1000,1000)
