from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = [choice(letters) for a in range(randint(8, 10))]
    password_list += [choice(numbers) for b in range(randint(2, 4))]
    password_list += [choice(symbols) for c in range(randint(2, 4))]

    shuffle(password_list)
    generated_password = "".join(password_list)
    password_input.delete(0, END)
    password_input.insert(0, generated_password)
    pyperclip.copy(generated_password)
    messagebox.showinfo(title="Copied to Clipboard!", message="Password Copied to Clipboard")

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():

    website_get = website_input.get()
    email_get = email_input.get()
    password_get = password_input.get()

    if len(website_get) == 0 or len(email_get) == 0 or len(password_get) == 0:
        messagebox.showinfo(title="Empty Fields", message="Oops! You have unfilled inputs! Please fix before proceeding.")
    else:
        is_okay = messagebox.askokcancel(title="Confirmation", message=f"These are the details entered: \nWebsite: {website_get}\nEmail: {email_get} \nPassword: {password_get}\n OK to save?")

        if is_okay:
            with open("./data.txt", "a") as data:
                data.write(f"{website_get} | {email_get} | {password_get}\n")
                website_input.delete(0, END)
                password_input.delete(0, END)
        else:
            messagebox.showinfo(title="Back", message="Please go back and edit your message")

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)
window.geometry("-1950-1600")

canvas = Canvas(width=200, height=200)
logo = PhotoImage(file="logo.png")
canvas.create_image(130, 100, image=logo)
canvas.grid(column=1, row=0)

website = Label(text="Website: ")
website.grid(column=0, row=1, sticky="e")
website_input = Entry(width=37)
website_input.grid(column=1, row=1, columnspan=2, sticky="w")
website_input.focus()

email = Label(text="Email/Username: ")
email.grid(column=0, row=2, sticky="e")
email_input = Entry(width=37)
email_input.grid(column=1, row=2, columnspan=2, sticky="w")
email_input.insert(0, "eldridge.huang12@gmail.com")

password = Label(text="Password: ")
password.grid(column=0, row=3, sticky="e")
password_input = Entry(width=21)
password_input.grid(column=1, row=3, sticky="w")
generate_btn = Button(text="Generate Password", width=11, command=generate_password)
generate_btn.grid(column=2, row=3, sticky="w")

add_btn = Button(text="Add", width=34, command=save)
add_btn.grid(column=1, row=4, columnspan=2, sticky="w")

window.mainloop()
