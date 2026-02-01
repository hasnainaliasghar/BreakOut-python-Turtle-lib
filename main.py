import turtle
import padel
import blocks
import ball
import ScoreBoard
import time

timmy = turtle.Turtle()
window = turtle.Screen()
ball = ball.Ball()
ScoreBoard = ScoreBoard.ScoreBoard()


window.bgcolor("black")
window.title("BreakOut")
window.setup(width=825)

pos_x = -320
pos_y = 290
Turt_blocks = []
for i in range(5):
    for j in range(7):
        block = blocks.Block(pos_x,pos_y)
        Turt_blocks.append(block)
        pos_x += 110

    pos_x *= -1
    pos_x += 130
    pos_y -= 50

padel = padel.Padel((0,-295))
window.listen()
window.onkeypress(padel.go_left,"Left")
window.onkeypress(padel.go_right,"Right")

window.tracer(0)

is_game_over = False

while not is_game_over:
    time.sleep(ball.ball_speed)
    window.update()
    ball.move()
    ball.left_bounce()
    ball.right_bounce()
    ball.top_bounce()

    if ball.distance(padel) < 50 :
        ball.bottom_bounce()

    for block in Turt_blocks:
        if(ball.distance(block) < 40):
            block.eliminate()
            Turt_blocks.remove(block)
            ball.bounce_back()
            ScoreBoard.updateScore()
            window.update()

    if not Turt_blocks:
        is_game_over = True
        print("Winner Winner!")
        ScoreBoard.winner()
        break

    if ball.Game_over():
        print("game_over")
        ScoreBoard.game_over_display()
        is_game_over = True
        break
window.mainloop()




