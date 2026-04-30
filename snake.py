from turtle import Turtle


STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
TURN_ANGLE = 90

class Snake:
    def __init__(self):
        self.segments = []
        self.setup()

    def setup(self):
        self.snake_length = 3
        self.starting_position = STARTING_POSITIONS
        for position in self.starting_position:
            self.snake_segment = Turtle()
            self.snake_segment.penup()
            self.snake_segment.goto(position)
            self.snake_segment.shape("square")
            self.snake_segment.color("moccasin")
            self.segments.append(self.snake_segment)

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(MOVE_DISTANCE)

    def left(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_angle = self.segments[seg_num - 1].heading()
            self.segments[seg_num].setheading(new_angle)
        self.segments[0].left(TURN_ANGLE)

    def right(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_angle = self.segments[seg_num - 1].heading()
            self.segments[seg_num].setheading(new_angle)
        self.segments[0].left(-TURN_ANGLE)