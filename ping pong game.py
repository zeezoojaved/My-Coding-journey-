import tkinter as tk
import random

# -----------------------------
# Window Setup
# -----------------------------
WIDTH = 1000
HEIGHT = 600

root = tk.Tk()
root.title("Modern Ping Pong")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#0f172a",
    highlightthickness=0
)
canvas.pack()

# -----------------------------
# Game Objects
# -----------------------------
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 120
BALL_SIZE = 20

# Left Paddle
left_paddle = canvas.create_rectangle(
    40,
    HEIGHT//2 - PADDLE_HEIGHT//2,
    40 + PADDLE_WIDTH,
    HEIGHT//2 + PADDLE_HEIGHT//2,
    fill="#38bdf8",
    outline=""
)

# Right Paddle
right_paddle = canvas.create_rectangle(
    WIDTH - 55,
    HEIGHT//2 - PADDLE_HEIGHT//2,
    WIDTH - 40,
    HEIGHT//2 + PADDLE_HEIGHT//2,
    fill="#f472b6",
    outline=""
)

# Ball
ball = canvas.create_oval(
    WIDTH//2 - BALL_SIZE//2,
    HEIGHT//2 - BALL_SIZE//2,
    WIDTH//2 + BALL_SIZE//2,
    HEIGHT//2 + BALL_SIZE//2,
    fill="white",
    outline=""
)

# Center Line
for y in range(0, HEIGHT, 30):
    canvas.create_rectangle(
        WIDTH//2 - 2,
        y,
        WIDTH//2 + 2,
        y + 15,
        fill="#334155",
        outline=""
    )

# -----------------------------
# Scores
# -----------------------------
left_score = 0
right_score = 0

score_text = canvas.create_text(
    WIDTH//2,
    50,
    text="0   :   0",
    fill="white",
    font=("Arial", 32, "bold")
)

# -----------------------------
# Ball Movement
# -----------------------------
ball_dx = random.choice([-6, 6])
ball_dy = random.choice([-4, 4])

# -----------------------------
# Controls
# -----------------------------
keys = set()

def key_press(event):
    keys.add(event.keysym)

def key_release(event):
    keys.discard(event.keysym)

root.bind("<KeyPress>", key_press)
root.bind("<KeyRelease>", key_release)

PADDLE_SPEED = 10

# -----------------------------
# Paddle Movement
# -----------------------------
def move_paddles():

    # Left Paddle (W/S)
    if "w" in keys or "W" in keys:
        x1, y1, x2, y2 = canvas.coords(left_paddle)
        if y1 > 0:
            canvas.move(left_paddle, 0, -PADDLE_SPEED)

    if "s" in keys or "S" in keys:
        x1, y1, x2, y2 = canvas.coords(left_paddle)
        if y2 < HEIGHT:
            canvas.move(left_paddle, 0, PADDLE_SPEED)

    # Right Paddle (Arrow Keys)
    if "Up" in keys:
        x1, y1, x2, y2 = canvas.coords(right_paddle)
        if y1 > 0:
            canvas.move(right_paddle, 0, -PADDLE_SPEED)

    if "Down" in keys:
        x1, y1, x2, y2 = canvas.coords(right_paddle)
        if y2 < HEIGHT:
            canvas.move(right_paddle, 0, PADDLE_SPEED)

# -----------------------------
# Reset Ball
# -----------------------------
def reset_ball(direction):

    global ball_dx, ball_dy

    canvas.coords(
        ball,
        WIDTH//2 - BALL_SIZE//2,
        HEIGHT//2 - BALL_SIZE//2,
        WIDTH//2 + BALL_SIZE//2,
        HEIGHT//2 + BALL_SIZE//2
    )

    ball_dx = direction * 6


    
    ball_dy = random.choice([-4, -3, 3, 4])

# -----------------------------
# Game Loop
# -----------------------------
def game_loop():

    global ball_dx, ball_dy
    global left_score, right_score

    move_paddles()

    canvas.move(ball, ball_dx, ball_dy)

    bx1, by1, bx2, by2 = canvas.coords(ball)

    # Top/Bottom Collision
    if by1 <= 0 or by2 >= HEIGHT:
        ball_dy *= -1

    # Paddle Collision
    left_coords = canvas.coords(left_paddle)
    right_coords = canvas.coords(right_paddle)

    # Left paddle hit
    if (
        bx1 <= left_coords[2]
        and by2 >= left_coords[1]
        and by1 <= left_coords[3]
        and ball_dx < 0
    ):
        ball_dx *= -1.05
        ball_dy *= 1.02

    # Right paddle hit
    if (
        bx2 >= right_coords[0]
        and by2 >= right_coords[1]
        and by1 <= right_coords[3]
        and ball_dx > 0
    ):
        ball_dx *= -1.05
        ball_dy *= 1.02

    # Score
    if bx1 <= 0:
        right_score += 1
        canvas.itemconfig(
            score_text,
            text=f"{left_score}   :   {right_score}"
        )
        reset_ball(1)

    if bx2 >= WIDTH:
        left_score += 1
        canvas.itemconfig(
            score_text,
            text=f"{left_score}   :   {right_score}"
        )
        reset_ball(-1)

    root.after(16, game_loop)  # ~60 FPS

# -----------------------------
# Start
# -----------------------------
game_loop()
root.mainloop()
