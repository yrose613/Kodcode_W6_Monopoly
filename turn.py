import random

from purchase import buy_property


def play_turn(player, opponent, game_board):
    name = player["name"]
    print(f"\n{name}'s turn | Balance: {player['balance']} NIS")
    input("Press Enter to roll\n")

    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    steps = dice1 + dice2

    # Keep the total before wrapping so we can check for the Start bonus.
    new_position = player["position"] + steps
    player["position"] = new_position % len(game_board)
    square = game_board[player["position"]]
    print(f"Dice: {dice1} + {dice2} = {steps} | Landed on: {square['name']}")

    # Landing on or passing Start earns one bonus before any payment.
    if new_position >= len(game_board):
        player["balance"] += 200
        print(f"{name} received 200 NIS for reaching Start.")

    if square["type"] == "property":
        if square["owner"] is None:
            buy_property(player, square)
        elif square["owner"] != player["number"]:
            rent = square["rent"]
            # A player with exactly enough to pay can continue with 0 NIS.
            if player["balance"] < rent:
                print(f"{name} cannot afford {rent} NIS in rent.")
                return False

            player["balance"] -= rent
            opponent["balance"] += rent
            print(f"{name} paid {opponent['name']} {rent} NIS in rent.")
    elif square["type"] == "tax":
        amount = square["amount"]
        if player["balance"] < amount:
            print(f"{name} cannot afford {amount} NIS in tax.")
            return False

        player["balance"] -= amount
        print(f"{name} paid {amount} NIS in tax.")

    return True
