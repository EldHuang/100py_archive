from english_words import get_english_words_set
from tkinter import *
import random, time

root = Tk()
wrds: str = ""
curr: int = 0
taking_test: bool = False
total_wpm = None
start = None

# ======================== #
#         FUNCTIONS        #
# ======================== #
def generate_wrds(user_input):
    global wrds
    eng_wrds = list(get_english_words_set(['web2']))

    lst_wrds:list = [random.choice(eng_wrds) for i in range(user_input)]
    for word in lst_wrds:
        wrds += f"{word} "

    generate_grid()

def generate_grid():
    test_box.config(state="normal")
    test_box.delete("1.0", "end")

    test_box.insert("end", wrds, "white")

    test_box.config(state="disabled")


def update_text(event):
    global wrds, curr, taking_test, total_wpm, start

    if not taking_test and start is None:
        start = time.perf_counter()
        taking_test = True

    if len(wrds) > 0:
        if curr< len(wrds) - 1:
            if event.char and event.char.isprintable():
                test_box.config(state='normal')

                if wrds[curr] == event.char:
                    test_box.tag_add("green", f"1.{curr}", f"1.{curr+1}")
                else:
                    test_box.tag_add("red", f"1.{curr}", f"1.{curr+1}")

                curr += 1
                test_box.config(state='disabled')
        else:
            end = time.perf_counter()
            elapsed = end - start
            total_wpm = (int(generate_num_wrds.get()) / elapsed) * 60
            total_wpm_lbl.config(text=f"{total_wpm:.2f} WPM")
            total_wpm_lbl.pack()



# ======================== #
#     CHECK USER INPUT     #
# ======================== #
generate_num_wrds = Entry(root)
generate_num_wrds.pack()

generate_num_wrds_submit_btn = Button(
    root,
    text="Submit",
    command=lambda: generate_wrds(int(generate_num_wrds.get()))
)
generate_num_wrds_submit_btn.pack()

# ======================== #
#         TEST BOX         #
# ======================== #
test_box = Text(wrap=WORD)
test_box.pack(padx=50, pady=50)

test_box.tag_config("white", foreground="white")
test_box.tag_config("green", foreground="green")
test_box.tag_config("red", foreground="red")
test_box.config(state="disabled")

total_wpm_lbl = Label(root, text=total_wpm, font=("Helvetica", 24, "bold"))

root.bind("<Key>", update_text)
root.mainloop()