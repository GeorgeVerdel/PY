restaurant_name = "George Restaurant"
menu = {
    "Pizza Margherita": 9.50,
    "Pasta Bolognese": 12.00,
    "Caesar Salad": 8.50,
    "Hamburger": 11.00
}


def show_menu(menu):
    print()
    print(f"=== Menu van {restaurant_name} ===")
    for dish, price in menu.items():
        print(f"{dish}: EUR {price:.2f}")


def place_order(menu):
    dish = input("Wat wilt u bestellen? ")
    if dish in menu:
        print(f"{dish} wordt besteld. De prijs is EUR {menu[dish]:.2f}.")
    else:
        print("Dit gerecht staat niet op het menu.")


print(f"Welkom bij {restaurant_name}!")

while True:
    print()
    print("Hoofdmenu")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")
    choice = input("Wat wilt u doen? ")

    if choice == "1":
        show_menu(menu)
    elif choice == "2":
        place_order(menu)
    elif choice == "3":
        print("Bedankt voor uw bezoek!")
        break
    else:
        print("Ongeldige invoer.")
