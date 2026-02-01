from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(0,-180)
        self.color("grey")
        self.write("0", align="center", font=("Arial", 70, "normal"))
        self.score = 0
        self.hideturtle()

    def updateScore(self):
        self.score += 1
        self.clear()
        self.goto(0,-180)
        self.write(str(self.score), align="center", font=("Arial", 70, "normal"))
        self.hideturtle()

    def game_over_display(self):
        self.goto(0,0)
        self.penup()
        self.color("red")
        self.write("Game Over!", align="center", font=("Arial", 100, "bold"))
        self.hideturtle()

    def winner(self):
        self.goto(0, 0)
        self.penup()
        self.color("khaki")
        self.write("Winner Winner!", align="center", font=("Arial", 70, "bold"))
        self.hideturtle()

