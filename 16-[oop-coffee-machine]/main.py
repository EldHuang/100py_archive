from werkzeug.http import is_resource_modified

from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

running = True
Menu = Menu()
CoffeeMaker = CoffeeMaker()
MoneyMachine = MoneyMachine()
drink_cost = 0

while running:
    print("Hello! Welcome to the Coffee Machine!\nHere are your drink options!\n",Menu.get_items())
    order = input("\nWhat is your order? >>> ")

    if order == "R":
        CoffeeMaker.report()
    elif order == "M":
        MoneyMachine.report()
    elif order == "S":
        running = False
    elif order != "S" and order != "R" and order != "M" and CoffeeMaker.is_resource_sufficient(Menu.find_drink(order)):
        for item in Menu.menu:
            if item.name == order:
                print("This Costs: ", "$",item.cost)
                drink_cost = item.cost
        if MoneyMachine.make_payment(drink_cost):
            CoffeeMaker.make_coffee(Menu.find_drink(order))
    else:
        print("Wrong Input. Try Again :(")

    print("\n\n\n")

print("See you later!!!")