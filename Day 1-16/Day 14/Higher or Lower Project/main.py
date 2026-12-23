import random, game_data, os, art

# Make sure you can't get current_person = last_person

score = 0
current_person = random.choice(game_data.data)
last_person = current_person
current_person = random.choice(game_data.data)
A = last_person
B = current_person
previous_person = 0
playing = True
different_people = True
guess = None

while playing:

    if current_person == last_person:
        different_people = False

    while not different_people:
        if current_person == last_person:
            current_person = random.choice(game_data.data)
            different_people = True

    print(art.logo)

    print(f"A: {last_person["name"]}, a {last_person["description"]} has {last_person["follower_count"]} million followers")
    print(f"B: Does {current_person["name"]} have higher or lower followers?")

    guess = input("Does A or B have more followers? >>> ").upper()

    if guess == "A" and A["follower_count"] > B["follower_count"]:
        print("You're right!")
        score += 1
    elif guess == "B" and A["follower_count"] < B["follower_count"]:
        print("You're right!")
        score += 1
    else:
        print("You're wrong.")
        playing = False

    if A["follower_count"] > B["follower_count"]:
        last_person = last_person
    elif A["follower_count"] < B["follower_count"]:
        last_person = current_person

    A = last_person

    current_person = random.choice(game_data.data)

    B = current_person

    os.system("clear")


print("You're Wrong :(\n")

if guess == "A":
    print(f"{current_person["name"]} had {current_person["follower_count"]-last_person["follower_count"]} million more subscribers")
elif guess == "B":
    print(f"{last_person["name"]} had {last_person["follower_count"]-current_person["follower_count"]} million more subscribers")


print(f"\nFinal Score: {score}")