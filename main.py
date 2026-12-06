from data import board
from turn import play_turn


def play_game():
    print("=== Monopoly ===")
    name1 = input("Player 1 name: ")
    name2 = input("Player 2 name: ")
    player1 = {"name": name1, "number": 1, "balance": 1500, "position": 0}
    player2 = {"name": name2, "number": 2, "balance": 1500, "position": 0}

    # Copy each square so property owners reset for every game.
    game_board = [square.copy() for square in board]
    player, opponent = player1, player2

    while True:
        payment_ok = play_turn(player, opponent, game_board)

        # Show both balances even on the turn that ends the game.
        print(f"Balances: {name1} {player1['balance']} NIS | "
              f"{name2} {player2['balance']} NIS")

        if not payment_ok:
            print(f"{player['name']} is bankrupt. {opponent['name']} wins!")
            break

        # Swap roles so the opponent takes the next turn.
        player, opponent = opponent, player


if __name__ == "__main__":
    play_game()
