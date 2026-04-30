import time
from turtle import Screen
from snake import Snake

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("slategrey")
screen.title("Snake Game")
screen.tracer(0)




snake = Snake()
game_is_on = True

def stop_game():
    global game_is_on
    game_is_on = False


screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
screen.onkey(stop_game, "Escape")
screen.listen()

while game_is_on:
    screen.update()
    time.sleep(0.2)

    snake.move()



screen.exitonclick()
