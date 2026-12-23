import time, os

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 750,
    "milk": 500,
    "coffee": 625,
    "money_in_machine": 0,
}

def count_coins():
    """Counts Coins & Change for Coffee Machine"""
    global money, change, cancel_order
    try:
        print("---------------------------------")
        penny = int(input("# of Pennies: "))
        money += penny*0.01
        print(f"Coins Collected: ${money:.2f}")
        print("---------------------------------")
        # ---------------------------------
        nickel = int(input("# of Nickels: "))
        money += nickel*0.05
        print(f"Coins Collected: ${money:.2f}")
        # ---------------------------------
        print("---------------------------------")
        dime = int(input("# of Dimes: "))
        money += dime*0.1
        print(f"Coins Collected: ${money:.2f}")
        # ---------------------------------
        print("---------------------------------")
        quarter = int(input("# of Quarters: "))
        money += quarter*0.25
        print(f"Coins Collected: ${money:.2f}")
        print("---------------------------------")

        change = money - MENU[order]["cost"]
        money -= change
        resources["money_in_machine"] += money
        if change > 0:
            print(f"Here is your change: ${change:.2f}")
        elif change == 0:
            print("No Change")
        elif change <= 0:
            print("Didn't enter sufficient amount \nTry Again.")
            order_cancel = input("Cancel Order? (y/n) ").upper()
            if order_cancel == "N":
                money = 0
                change = 0
                count_coins()
            elif order_cancel == "Y":
                print("Canceling order... ")
                cancel_order = True
                reset_screen()
                print("---------------------------------")
    # ---------------------------------
    except TypeError or ValueError:
        print("Wrong input\nTry Again\n")
        count_coins()


def make_order():
    global resources
    print("Making Order...")

    if resources["water"] - MENU[order]["ingredients"]["water"] < 0:
        print(f"Insufficient Water. Add {abs(resources["water"])}ml")
        resources["water"] = 0
    if resources["coffee"] - MENU[order]["ingredients"]["coffee"] < 0:
        print(f"Insufficient Coffee. Add {abs(resources["coffee"])}ml")
        resources["coffee"] = 0
    if (resources["milk"] - MENU[order]["ingredients"]["milk"] < 0) and order in ["latte", "cappuccino"]:
        print(f"Insufficient Milk. Add {abs(resources["milk"])}ml")
        resources["milk"] = 0
    if resources["water"] - MENU[order]["ingredients"]["water"] >= 0 and resources["coffee"] - MENU[order]["ingredients"]["coffee"] >= 0 and resources["milk"] - MENU[order]["ingredients"]["milk"] >= 0:
        resources["water"] -= MENU[order]["ingredients"]["water"]
        if order == "latte" or order == "cappuccino":
            resources["milk"] -= MENU[order]["ingredients"]["milk"]
        resources["coffee"] -= MENU[order]["ingredients"]["coffee"]

    if resources["water"] < 0 or resources["coffee"] < 0 or resources["milk"] < 0:
        print(f"Sorry. Refund: ${MENU[order]["cost"]+abs(change):.2f}")

    time.sleep(1)

    if resources["water"] > 0 and resources["coffee"] > 0 and resources["milk"] > 0:
        print(f"Here is your {order}! Enjoy! ☕️")

def reset_screen():
    for i in range(3, 0, -1):
        print(f"Screen Reset in... {i}...")
        time.sleep(1)
    os.system("clear")



# Starting Resources
money = 0
change = 0

cancel_order = False
make_coffee = True

while make_coffee:
    order = input("What would you like? Tap 'O' for Options >>> ").lower()
    if order == "o":
        print("""
        Espresso: $1.50
        Latte: $2.50
        Cappuccino: $3.00
        ~~~~~~~~~~~~~~~~~~~
        Clear: Clear Screen
        Resource: Check Resources
        Stop: Machine Shut Down
        """)
    if order == "stop":
        make_coffee = False
    elif order == "resource":
        print(f"""
        Water: {resources["water"]}ml
        Milk: {resources["milk"]}ml
        Coffee Beans: {resources["coffee"]}ml
        """)
    elif order == "clear":
        reset_screen()
    try:
        if order != "o" and order != "stop" and order != "resource" and order != "clear":
            print(f"Cost: ${MENU[order]["cost"]}0")
            count_coins()

            if not cancel_order:
                make_order()
            else:
                cancel_order = False
    except KeyError:
        print("Wrong Input Value. Try Again")

    money = 0
    change = 0
    cancel_order = False


print("\n\nMachine Shut Down... 🫤")

