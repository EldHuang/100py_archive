from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(background=THEME_COLOR, padx=20,pady=20)

        self.canvas = Canvas()
        self.canvas.config(background="white", height=250, width=300)
        self.q_text = self.canvas.create_text(
            150,
            125,
            text="",
            fill="Black",
            width=250,
            font=("Ariel", 20, "italic")
        )
        self.canvas.grid(row=1,column=0,columnspan=2, pady=50)

        self.score = Label(text=f"Score: 0", foreground="white", background=THEME_COLOR,font=("Ariel", 14))
        self.score.grid(column=1,row=0)

        true_img = PhotoImage(file="./images/true.png")
        self.yes_btn = Button(image=true_img, highlightthickness=0, command=self.yes)
        self.yes_btn.grid(column=0, row=2)

        false_img = PhotoImage(file="./images/false.png")
        self.no_btn = Button(image=false_img, highlightthickness=0, command=self.no)
        self.no_btn.grid(column=1, row=2)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(background="white")
        if self.quiz.still_has_questions():
            self.score.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.q_text, text=q_text)
        else:
            self.canvas.itemconfig(self.q_text, text=f"You've reached the end of the quiz! Final Score: {self.quiz.score}/10")
            self.no_btn.config(state="disabled")
            self.yes_btn.config(state="disabled")

    def yes(self):
        self.give_feedback(self.quiz.check_answer(user_answer="true"))

    def no(self):
        self.give_feedback(self.quiz.check_answer(user_answer="false"))

    def give_feedback(self, is_right):
        if is_right:
            self.canvas.config(background="green")
        else:
            self.canvas.config(background="red")
        self.window.after(1000, self.get_next_question)