from tkinter import *
import math, platform, os

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    global reps
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    title.config(text="Pomodoro")
    check.config(text="")
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global reps
    reps += 1

    if reps % 8 == 0:
        title.config(text="Break", fg=RED)
        countdown(LONG_BREAK_MIN * 60)
    elif reps % 2 == 1:
        title.config(text="Work", fg=GREEN)
        countdown(WORK_MIN * 60)
    elif reps % 2 == 0:
        title.config(text="Break", fg=PINK)
        countdown(SHORT_BREAK_MIN * 60)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def countdown(count):
    """count = float in MINUTES, add '* 60' to turn into seconds which is what countdown uses"""
    minutes = math.floor(count / 60)
    seconds = round(count % 60)
    if 9 >= seconds >= 0:
        seconds = f"0{int(seconds)}"
    canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
    if count > 0:
        global timer
        timer = window.after(1000, countdown, count - 1)
    else:
        window.bell()
        window.deiconify()
        window.lift()

        # This brings the Python app to the front natively without locking focus
        if platform.system() == "Darwin":
            os.system('''/usr/bin/osascript -e 'tell app "Finder" to set frontmost of process "Python" to true' ''')

        start_timer()
        if reps % 2 == 0:
            check.config(text=check.cget("text") + "✓")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro Timer")
window.config(padx=50, pady=50, bg=YELLOW)
# window.geometry("-1900-1600")

canvas = Canvas(width=200,height=224, bg=YELLOW, highlightthickness=0)
tomato = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato)
timer_text = canvas.create_text(103, 130, text="00:00", font=(FONT_NAME, 32, "bold"))
canvas.grid(column=1, row=1)

title = Label(text="Pomodoro", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 48))
title.grid(column=1, row=0)

start_button = Button(text="Start", highlightbackground=YELLOW, command=start_timer)
start_button.grid(column=0, row=2)

check = Label(text="", font=(FONT_NAME, 36), fg=GREEN, bg=YELLOW)
check.grid(column=1, row=2)

reset_button = Button(text="Restart", highlightbackground=YELLOW, command=reset_timer)
reset_button.grid(column=2, row=2)

if platform.system() == "Darwin":
    os.system('''/usr/bin/osascript -e 'tell app "Finder" to set frontmost of process "Python" to true' ''')

window.mainloop()
