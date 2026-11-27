from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine


MENU = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

machine_on = True
while machine_on:
    user_input = input(f"What would you like? ({Menu.get_items(self=MENU)}): ").lower()
    if user_input == "off":
        break
    elif user_input == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        choosen_drink = MENU.find_drink(user_input)
        if choosen_drink == None:
            print("Type a valid option!")
        else:
            if coffee_maker.is_resource_sufficient(choosen_drink):
                if money_machine.make_payment(choosen_drink.cost):
                    coffee_maker.make_coffee(choosen_drink)