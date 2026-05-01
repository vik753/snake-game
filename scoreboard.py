from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Roboto", 18, "bold")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.init()

    def init(self):
        self.hideturtle()
        self.penup()
        self.color("white")  # text color
        self.goto(0, 270)
        self.set_score(0)

    def set_score(self, score):
        self.score = score
        self.clear()
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    def get_score(self):
        return self.score

    def game_over(self):
        self.goto(0, 0)
        self.write(f"GAME OVER", align=ALIGNMENT, font=FONT)
