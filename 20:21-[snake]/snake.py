from turtle import Screen, Turtle
import time

starting_pos = [(0, 0), (-20, 0), (-40, 0)]

class Snake:
    def __init__(self):
        self.segments = []
        self.screen = Screen()
        self.create_snake()
        self.direction_changed = False

    def create_snake(self):
        for position in starting_pos:
            self.add_segment(position)

    def add_segment(self, position):
        new_turtle = Turtle("square")
        new_turtle.penup()
        new_turtle.goto(position)
        new_turtle.color("white")
        self.segments.append(new_turtle)
        self.screen.update()

    def extend(self):
        self.add_segment(self.segments[-1].position())

    def move_snake(self):
        for seg_num in range(len(self.segments)-1, 0, -1):
            self.segments[seg_num].goto(self.segments[seg_num - 1].xcor(), self.segments[seg_num - 1].ycor())
        self.segments[0].forward(20)
        self.direction_changed = False  # Reset the lock after the snake actually moves!

    def up(self):
        if self.segments[0].heading() != 270 and not self.direction_changed:
            self.segments[0].setheading(90)
            self.direction_changed = True

    def down(self):
        if self.segments[0].heading() != 90 and not self.direction_changed:
            self.segments[0].setheading(270)
            self.direction_changed = True

    def left(self):
        if self.segments[0].heading() != 0 and not self.direction_changed:
            self.segments[0].setheading(180)
            self.direction_changed = True

    def right(self):
        if self.segments[0].heading() != 180 and not self.direction_changed:
            self.segments[0].setheading(0)
            self.direction_changed = True

