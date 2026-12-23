from tkinter import *

window = Tk()
window.minsize(width=250, height=100)

def calculate():
    result.config(text=round(float(user_input.get()) * 1.60934, 2))

user_input = Entry(width=10)
user_input.grid(column=1, row=0)

Miles = Label(text="Miles")
Miles.grid(column=2, row=0)

isEqualTo = Label(text="is equal to")
isEqualTo.grid(column=0, row=1, padx=10)

result = Label(text=0)
result.grid(column=1, row=1)

Kilometers = Label(text="Km")
Kilometers.grid(column=2, row=1)

Calculate = Button(text="Calculate", command=calculate)
Calculate.grid(column=1, row=2)



window.mainloop()