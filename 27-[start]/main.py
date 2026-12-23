import tkinter

window = tkinter.Tk()
window.title("Eldridge's GUI Program")
window.minsize(500, 300)


def change_title():
    window.title(my_input.get())

my_label = tkinter.Label(text="Hello World!", font=("Times New Roman", 24, "bold"))
my_label.grid(column=0, row=0)

my_button = tkinter.Button(text="Click Me!!!", command=change_title)
my_button.grid(column=1, row=1)

my_second_button = tkinter.Button(text="Another Button")
my_second_button.grid(column=2, row=0)

my_input = tkinter.Entry()
my_input.grid(column=4, row=3)




window.mainloop()