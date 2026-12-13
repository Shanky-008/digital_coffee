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
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


def money_inserted():
    """Calculates and returns the total money inserted"""
    print('Please insert coins')
    quarters = int(input('how many quarters: '))
    dimes = int(input('how many dimes: '))
    nickels = int(input('how many nickles: '))
    pennies = int(input('how many pennies: '))
    total_money = quarters * 0.25 + dimes * 0.10 + nickels * 0.05 + pennies * 0.01
    print(f"Total Money inserted is: ${round(total_money,2)}")
    return round(total_money,2)

def is_resource_sufficient(ingredients):
    """ Returns True if resources are enough, else False"""
    for ingredient,quantity in ingredients.items():
        if resources[ingredient] < quantity:
            print(f"sorry there is not enough {ingredient}")
            return False
    return True

def transaction_done(cost):
    """Handles the transactions. Checks if money inserted is enough. If it is returns True, else returns False"""
    print(f"Cost of your drink is ${cost}")
    total_money = money_inserted()
    if total_money<cost:
        print('Money inserted is not enough. It has been refunded')
        return False
    change = round(total_money-cost,2)
    print("Transaction successful ")
    print(f" Your change is ${change}")
    return True

def make_coffee(drink,ingredients):
    """Makes the coffee. Deducts the resources used from the resources dictionary"""
    for ingredient,quantity in ingredients.items():
        resources[ingredient] -= quantity

    print(f"Your {drink} is ready!! Enjoy.")

def report():
    """Prints the report of the machine"""
    for ingredient,quantity in resources.items():
        print(f"{ingredient} : {quantity}")
    print(f"Profit: ${profit}")


profit = 0
while True:
    drink = input('What would you like? (espresso/latte/cappuccino): ')
    if drink == 'report':
        report()
    elif drink == 'off':
        break
    elif drink in MENU:
        ingredients = MENU[drink]['ingredients']
        cost = MENU[drink]["cost"]
        if is_resource_sufficient(ingredients):
            if transaction_done(cost):
                make_coffee(drink,ingredients)
                profit+=cost
    else:
        print('Invalid input. Please try again.')












