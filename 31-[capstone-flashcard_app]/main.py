from tkinter import *
import pandas, random

# ============================= CONSTANTS ============================= #
BACKGROUND_COLOR = "#B1DDC6"
ON_CARD = 0
CARD_SIDE = "English"
WAIT_TIME = 1000
card_num = 1
current_card = None
timer = None
# ============================= READ / CHOOSE CSV ============================= #

try:
    words_dict = (pandas.DataFrame(pandas.read_csv("./data/to_learn_words.csv")))
    if words_dict.empty:
        print("EMPTY")
        words_dict = (pandas.DataFrame(pandas.read_csv("./data/mandarin_char.csv")))
    print("LEARN")
except FileNotFoundError:
    words_dict = (pandas.DataFrame(pandas.read_csv("./data/mandarin_char.csv")))
    print("FileNotFound")

words_dict = words_dict.to_dict("records")
to_learn_dict = words_dict.copy()
starting_length = len(words_dict)
print(to_learn_dict)

# ============================= REMOVE CARD ============================= #

def remove_card():
    global current_card, to_learn_dict
    del to_learn_dict[to_learn_dict.index(current_card)]
    with open("./data/to_learn_words.csv", "w") as file:
        file.write("Mandarin,English\n")
        for char in to_learn_dict:
            file.write(f"{char["Mandarin"]},{char["English"]}\n")

# ============================= NO BUTTON ============================= #

def yes():
    global timer
    window.after_cancel(timer)
    remove_card()
    new_card()

# ============================= FLIP CARD ============================= #

def flip_card():
    global current_card, timer
    language.config(text="English", background="#91C1AF", foreground="white")
    canvas.itemconfig(flashcard, image=back_img)
    word.config(text=current_card["English"], background="#91C1AF", foreground="white")
    timer = window.after(WAIT_TIME, new_card)

# ============================= NEW CARD GENERATION ============================= #

def new_card():
    global current_card, timer, card_num, words_dict, to_learn_dict
    window.after_cancel(timer)
    if card_num == starting_length:
        canvas.itemconfig(flashcard, image=front_img)
        language.config(text="", foreground="black", background="white")
        word.config(text="All Finished!", foreground="black", background="white")
        window.after_cancel(timer)
    elif card_num >= starting_length:
        pass
    else:
        current_card = random.choice(words_dict)
        # CHANGE ATTRIBUTES
        if True:
            canvas.itemconfig(flashcard, image=front_img)
            language.config(text="Mandarin", foreground="black", background="white")
            word.config(text=current_card["Mandarin"], foreground="black", background="white")
        words_dict.remove(current_card)
        timer = window.after(WAIT_TIME, flip_card)
    card_num += 1

# ============================= UI SETUP ============================= #

window = Tk()
window.title("Flashy Flashcards")
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)

canvas = Canvas()
canvas.config(width=800, height=526, background=BACKGROUND_COLOR, highlightthickness=0)
back_img = PhotoImage(file="images/card_back.png")
front_img = PhotoImage(file="images/card_front.png")
flashcard = canvas.create_image(400, 263, image=front_img)
canvas.grid(column=0, row=0, columnspan=2)

language = Label(text="", font=("Ariel", 40, "italic"), bg="white", foreground="black")
language.place(x=400,y=150, anchor="center")

word = Label(text="", font=("Ariel", 60, "bold"), bg="white", foreground="black")
word.place(x=400,y=263, anchor="center")

no_img = PhotoImage(file="images/wrong.png")
no_btn = Button(image=no_img, highlightthickness=0, borderwidth=0, command=new_card)
no_btn.grid(column=0, row=1)

yes_img = PhotoImage(file="images/right.png")
yes_btn = Button(image=yes_img, highlightthickness=0, borderwidth=0, command=yes)
yes_btn.grid(column=1, row=1)

timer = window.after(0, new_card)

window.mainloop()
