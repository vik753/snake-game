import time
from turtle import Screen, Turtle

from food import Food
from scoreboard import Scoreboard
from snake import Snake

GAME_SPEED = 0.2

screen = Screen()
scoreboard = Scoreboard()
screen.setup(width=600, height=600)
screen.bgcolor("slategrey")
screen.title("Snake Game")
screen.tracer(0)
scoreboard.set_score(scoreboard.get_score())

snake = Snake()
food = Food()

def stop_game():
    global game_is_on
    game_is_on = False


screen.listen()
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(stop_game, "Escape")

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(GAME_SPEED)

    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        GAME_SPEED -= 0.001
        food.refresh()
        snake.grow()
        scoreboard.set_score(scoreboard.get_score() + 1)

    # Detect collision with wall
    if snake.head.xcor() > 295 or snake.head.xcor() < -295 or  snake.head.ycor() > 295 or  snake.head.ycor() < -295:
        game_is_on = False
        scoreboard.game_over()

    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()




screen.exitonclick()
