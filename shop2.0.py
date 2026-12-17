print("Welcome to the Fantasy Item Shop!")
player_name = input("What is your name? ")

player_gold = 100
inventory = []
shop_items = ['Sword', 'Shield', 'Potion', 'Bow']
prices = {'Sword': 50, 'Shield': 40, 'Potion': 20, 'Bow': 60}


def show_menu():
    print()
    print("=== Fantasy Item Shop ===")
    i = 1
    for item in shop_items:
        print(f"{i}. Buy {item} ({prices[item]} gold)")
        i += 1
    print("5. View Inventory")
    print("6. Exit Shop")


def show_inventory(inventory):
    print()
    print("Your inventory:")
    if inventory:
        for item in inventory:
            print(f"- {item}")
    else:
        print("Your inventory is empty.")


def can_buy(gold, price):
    return gold >= price


def buy_item(gold, inventory, item_name, price):
    if can_buy(gold, price):
        gold -= price
        inventory.append(item_name)
        print()
        print(f"You bought a {item_name}!")
        print(f"Remaining gold: {gold}")
    else:
        print()
        print("You don't have enough gold!")
    return gold


print()
print(f"Hello {player_name}! You have {player_gold} gold.")

while True:
    show_menu()

    print()
    choice = input("What would you like to do? ")
    item_to_buy = ""

    match choice:
        case "1":
            item_to_buy = shop_items[0]
        case "2":
            item_to_buy = shop_items[1]
        case "3":
            item_to_buy = shop_items[2]
        case "4":
            item_to_buy = shop_items[3]
        case "5":
            show_inventory(inventory)
        case "6":
            print()
            print(f"Thanks for visiting, {player_name}!")
            print(f"You have {player_gold} gold left.")
            break

    if item_to_buy != "":
        player_gold = buy_item(
            player_gold, inventory, item_to_buy, prices[item_to_buy]
        )
