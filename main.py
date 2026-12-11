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

# Todo 1: ask the user about what they want also report
# Todo 2: check if the resources are enough to make the users drink
# Todo 3: if resources are enough then ask the user to enter the coins
# Note:  $0.25, dimes = $0.10, nickles = $0.05, pennies = $0.01
# Todo 4: process all the coins find the total value of all the coins inserted
# Todo 5: check if the transaction has gone through. check if enough money has been put in. else refund the money.
# Todo 6: if transaction has gone through add the cost of the drink into the profit.
# Todo 7: if too much money has been inputed the machine must give a refund.

def money_inserted():
    print('Please insert coins')
    quarters = int(input('how many quarters: '))
    dimes = int(input('how many dimes: '))
    nickles = int(input('how many nickles: '))
    pennies = int(input('how many pennies: '))
    total_money = quarters * 0.25 + dimes * 0.10 + nickles * 0.05 + pennies * 0.01
    print(total_money)
    return total_money

profit = 0
while True:
    drink = input('What would you like? (espresso/latte/cappuccino): ')

    if drink == 'espresso':
        cost = MENU[drink]['cost']
        print(f"total cost of your drink is {cost}")
        if resources['water']>=MENU[drink]['ingredients']['water'] and resources['coffee']>=MENU[drink]['ingredients']['coffee']:
            total_money = money_inserted()
            if total_money >= cost:
                change = total_money - cost
                resources["water"] -= MENU[drink]['ingredients']['water']
                resources["coffee"] -= MENU[drink]['ingredients']["coffee"]
                print(f"here is change ${change}.")
                print(f"Here is your {drink}.Enjoy!!")
                profit += cost
            else:
                print('Sorry thats not enough money. Your money has been refunded')

        else:
            print(f"sorry there is not enough resources to prepare the drink")


    elif drink == 'latte' or drink == 'cappuccino':
        cost = MENU[drink]['cost']
        print(f"total cost of your drink is {cost}")
        if resources['water'] >= MENU[drink]['ingredients']['water'] and resources['coffee'] >= MENU[drink]['ingredients']['coffee'] and resources['milk']>=MENU[drink]['ingredients']['milk']:
            total_money = money_inserted()
            if total_money >= cost:
                change = total_money - cost
                resources["water"] -= MENU[drink]['ingredients']['water']
                resources["coffee"] -= MENU[drink]['ingredients']["coffee"]
                resources["milk"] -= MENU[drink]['ingredients']['milk']
                print(f"here is your change ${change}.")
                print(f"Here is your {drink}.Enjoy!!")
                profit += cost
            else:
                print('Sorry thats not enough money. Your money has been refunded')

        else:
            print("Sorry, there are not enough resources to prepare your drink")

    elif drink == 'report':
        for i in resources:
            print(i, resources[i])
        print(f"the profit is: {profit}")
    else:
        if drink == 'off':
            break
        else:
            print('invalid input. Please try again.')
            










