import turtle, pandas

screen = turtle.Screen()
screen.title("U.S. States Game")

IMAGE = "./blank_states_img.gif"
screen.bgpic(IMAGE)

game_on = True
states_guessed_correctly = 0
correct_guesses = []
answer_state = ""
states_list = pandas.read_csv("./50_states.csv")
states = states_list.state

while game_on:
    if states_guessed_correctly != 50:
        answer_state = turtle.textinput(title=f"{states_guessed_correctly}/50 States Correct", prompt="What's another state's name?").title()
    if states_guessed_correctly == 50 or answer_state == "Exit":
        game_on = False

    for i in range(50):
        state_on = states_list["state"][i]
        if (state_on == answer_state) and state_on not in correct_guesses:
            correct_guesses.append(state_on)
            states_guessed_correctly += 1
            turtle.penup()
            turtle.hideturtle()
            turtle.goto(states_list["x"][i], states_list["y"][i])
            turtle.write(arg=state_on, align="left", font=("Arial", 12, "normal"))
    print(states_guessed_correctly)

with open("./learning_states", mode="w") as learn:
    for i in range(50):
        if states[i] not in correct_guesses:
            learn.write(f"{states[i]}\n")

