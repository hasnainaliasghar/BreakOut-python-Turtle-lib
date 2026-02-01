from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("circle")
        self.color("medium aquamarine")
        self.shapesize(1.5)
        self.speed(6)
        self.ball_speed = 0.001
        self.x_move = 2
        self.y_move = 2


    def move(self):
        newx = self.xcor() - self.x_move
        newy = self.ycor() - self.y_move
        self.goto(newx, newy)

    def left_bounce(self):
        if(self.xcor() < -380):
            self.x_move = -self.x_move
            self.move()

    def right_bounce(self):
        if(self.xcor() > 380):
            self.x_move = -self.x_move
            self.move()

    def bottom_bounce(self):
        self.y_move = -self.y_move
        self.move()

    def top_bounce(self):
        if(self.ycor() > 290):
            self.y_move = -self.y_move
            self.move()
    def bounce_back(self):
        self.y_move = -self.y_move
        self.move()

    def Game_over(self):
        if(self.ycor() < -380):
            self.speed("fastest")
            self.goto(0,0)
            return True