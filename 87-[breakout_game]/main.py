from tkinter import *
import random, time

def move_left(event):
    # Paddle not off-screen
    curr_x1 = canvas.coords(paddle)[0]
    if curr_x1 > 0:
        canvas.move(paddle, -P_SPEED, 0)

def move_right(event):
    # Paddle not off-screen
    curr_x2 = canvas.coords(paddle)[2]
    if curr_x2 < 800:
        canvas.move(paddle, P_SPEED, 0)

root = Tk()
root.geometry("800x600")

canvas = Canvas(root, width=800, height=600)
canvas.pack()

# PADDLE
PX1 = 350
PY1 = 560
PX2 = 450
PY2 = 570
P_SPEED = 50
paddle = canvas.create_rectangle(PX1, PY1, PX2, PY2, fill='white')

# BALL
BX1 = 392.5
BY1 = 300
BX2 = BX1 + 15
BY2 = BY1 + 15
ball = canvas.create_oval(BX1, BY1, BX2, BY2, fill="white")

random_x = random.randint(-5, 5)
random_y = random.randint(4, 7)

# SCORE TEXT
SCORE = 0
score = canvas.create_text(
    700,
    35,
    text=f"Score: {SCORE}",
    font=("Times New Roman", 24, "bold")
)

# BRICKS
bricks = []


class Brick:
    def __init__(self, x, y):
        self.brick = canvas.create_rectangle(x, y, x + 50, y + 15, fill="white")

    def check_collision(self, b_coords):
        brick_coords = canvas.coords(self.brick)
        if not brick_coords:
            return False

        ball_x = (b_coords[2] + b_coords[0]) / 2
        ball_y = (b_coords[3] + b_coords[1]) / 2

        touching_ball = (
                brick_coords[0] <= ball_x <= brick_coords[2] and
                brick_coords[1] <= ball_y <= brick_coords[3]
        )

        if touching_ball:
            canvas.delete(self.brick)
            return True
        return False

x = 0
y = 100
for row in range(0, 10):
    for column in range(0, 20):
        bricks.append(Brick(x, y))
        x += 55
    x = 0
    y += 20


def update():
    global random_x, random_y, SCORE

    # Move ball
    canvas.move(ball, random_x, random_y)

    # Get current coordinates
    b_coords = canvas.coords(ball)
    p_coords = canvas.coords(paddle)

    ball_x = (b_coords[2] + b_coords[0]) / 2
    ball_y = (b_coords[3] + b_coords[1]) / 2

    # ==== Wall collisions ==== #
    # Right Wall
    if b_coords[2] > 800:
        random_x = -abs(random_x)
        overlap = b_coords[2] - 800
        canvas.move(ball, -overlap, 0)
    # Left Wall
    elif b_coords[0] < 0:
        random_x = abs(random_x)
        overlap = abs(b_coords[0])
        canvas.move(ball, overlap, 0)
    # Top Wall
    if b_coords[1] < 0:
        random_y = abs(random_y)
        overlap = abs(b_coords[1])
        canvas.move(ball, 0, overlap)

    # ==== Paddle Collision ==== #
    hit_paddle = (
            p_coords[0] <= ball_x <= p_coords[2] and
            p_coords[1] <= b_coords[3] <= p_coords[3] and
            random_y > 0
    )

    if hit_paddle:
        random_y = -abs(random_y)
        overlap = b_coords[3] - p_coords[1]
        canvas.move(ball, 0, -overlap)

        offset = ball_x - (p_coords[0] + p_coords[2]) / 2
        random_x = offset / 15

    # ==== Brick Collisions ==== #
    hit_brick = False
    for brick in bricks[:]:  # Iterate over a copy of the list safely
        if brick.check_collision(b_coords):
            bricks.remove(brick)
            hit_brick = True
            SCORE += 5
            canvas.itemconfigure(score, text=f"Score: {SCORE}")
            break  # Stop checking after hitting one brick per frame

    if hit_brick:
        random_y = -random_y  # Bounce vertically off the brick

    # ==== Reset Ball ==== #
    if b_coords[3] > 600:
        time.sleep(0.5)
        random_x = random.choice([-4, 4])
        random_y = random.randint(4, 7)
        SCORE -= 1

        canvas.itemconfigure(score, text=f"Score: {SCORE}")
        canvas.moveto(ball, 400, 300)

    root.after(16, update)


root.bind("<Left>", move_left)
root.bind("<Right>", move_right)

update()
root.mainloop()