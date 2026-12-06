def buy_property(player, square):
    price = square["price"]
    square_name = square["name"]

    # A purchase is optional, so being short of cash just ends the turn.
    if player["balance"] < price:
        print(f"{player['name']} cannot afford {square_name} ({price} NIS).")
        return

    # Keep asking about the same property until the player enters y or n.
    while True:
        choice = input(f"Buy {square_name} for {price} NIS? [y/n]: ")

        if choice == "y":
            player["balance"] -= price
            square["owner"] = player["number"]
            print(f"{player['name']} bought {square_name}.")
            return
        elif choice == "n":
            return

        print("Please enter y or n.")
