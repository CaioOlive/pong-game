from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("PONG")
screen.tracer(0)

paddle_r = Paddle((350, 0))
paddle_l = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(fun=paddle_r.go_up, key="Up")
screen.onkeypress(fun=paddle_r.go_down, key="Down")
screen.onkeypress(fun=paddle_l.go_up, key="w")
screen.onkeypress(fun=paddle_l.go_down, key="s")

game = True
while game:
    screen.update()
    ball.move()
    time.sleep(ball.ball_speed)

    if ball.ycor() < -280 or ball.ycor() > 280:
        ball.bounce_y()

    if (ball.distance(paddle_r) < 50 and ball.xcor() > 320) or (ball.distance(paddle_l) < 50 and ball.xcor() < -320):
        ball.bounce_x()
    
    if ball.xcor() > 380:
        scoreboard.increase_score_l()
        ball.restart()

    if ball.xcor() < -380:
        scoreboard.increase_score_r()
        ball.restart()


screen.exitonclick()