# Terminal Monopoly

Write a game for two players on a 24-square board. Players take turns moving around the board, buying properties, and paying rent to each other. The game ends when one player goes bankrupt.

## How to Play

Ask for both players' names and place them on the Start square. Each player begins with 1,500 NIS. Player 1 goes first. Alternate players after each turn.

At the start of each turn, display the current player's name and balance. When the player presses `Enter`, roll two dice, each with a result from 1 to 6. Move the player by the sum of the two rolls. Display both dice results and the name of the square where the player landed.

After the last square, wrap around to the beginning of the board. A player who passes or lands on Start receives 200 NIS once that turn.

## Square Actions

- **Unowned property** — If the player can afford it, display the price and ask whether they want to buy it. If they enter `y`, deduct the price from their balance and update ownership. If they enter `n`, leave the property unowned. For any other input, ask again.
- **Opponent's property** — Transfer the rent specified in the `rent` field from the current player to the property owner.
- **Tax** — Deduct the sum specified in the `amount` field from the player's balance.
- **Free Parking or the player's own property** — End the turn without a payment.
- **Start** — Award 200 NIS under the rule for passing or landing on Start.

## Ending the Game

At the end of every completed turn, display both players' balances. If a player cannot afford a mandatory payment, that player goes bankrupt and the opponent wins. A player who has exactly enough to pay makes the payment and continues with a balance of 0 NIS.

## Optional Bonus

- **Go to Jail** — Add a square that sends the player to jail and makes them skip their next turn.
- **Surprise cards** — Add a square that randomly selects a card from a list of dictionaries. Each card contains a message and an amount that the player receives or pays.

## Board Data

Copy the list below into your program. Each dictionary represents one square, and a player's position is that square's index in the list. Cities and railway stations are properties players can buy. The `owner` field starts at `None` and is updated to the number of the player who buys the property, either 1 or 2.

```python
board = [
    {"name": "Start", "type": "start"},
    {"name": "Kiryat Shmona", "type": "property",
     "price": 60, "rent": 15, "owner": None},
    {"name": "Safed", "type": "property", "price": 80, "rent": 20, "owner": None},
    {"name": "Tiberias", "type": "property", "price": 100, "rent": 25, "owner": None},
    {"name": "Income Tax", "type": "tax", "amount": 150},
    {"name": "Galilee Train Station", "type": "property",
     "price": 200, "rent": 50, "owner": None},
    {"name": "Acre", "type": "property", "price": 120, "rent": 30, "owner": None},
    {"name": "Nahariya", "type": "property", "price": 140, "rent": 35, "owner": None},
    {"name": "Karmiel", "type": "property", "price": 140, "rent": 35, "owner": None},
    {"name": "Haifa", "type": "property", "price": 180, "rent": 45, "owner": None},
    {"name": "Hadera", "type": "property", "price": 180, "rent": 45, "owner": None},
    {"name": "Netanya", "type": "property", "price": 200, "rent": 50, "owner": None},
    {"name": "Free Parking", "type": "parking"},
    {"name": "Ashkelon", "type": "property", "price": 220, "rent": 55, "owner": None},
    {"name": "Ashdod", "type": "property", "price": 240, "rent": 60, "owner": None},
    {"name": "Beer Sheva", "type": "property", "price": 260, "rent": 65, "owner": None},
    {"name": "Municipal Tax", "type": "tax", "amount": 100},
    {"name": "Gush Dan Train Station", "type": "property",
     "price": 200, "rent": 50, "owner": None},
    {"name": "Rehovot", "type": "property", "price": 260, "rent": 65, "owner": None},
    {"name": "Rishon LeZion", "type": "property",
     "price": 280, "rent": 70, "owner": None},
    {"name": "Ramat Gan", "type": "property", "price": 300, "rent": 75, "owner": None},
    {"name": "Herzliya", "type": "property", "price": 320, "rent": 80, "owner": None},
    {"name": "Tel Aviv-Yafo", "type": "property",
     "price": 350, "rent": 90, "owner": None},
    {"name": "Jerusalem", "type": "property", "price": 400, "rent": 100, "owner": None},
]
```

## Example Terminal Output

```text
=== Monopoly ===
Noa's turn | Balance: 1500 NIS
Press Enter to roll
Dice: 1 + 2 = 3 | Landed on: Tiberias
Buy Tiberias for 100 NIS? [y/n]: y
Noa bought Tiberias.
Balances: Noa 1400 NIS | Daniel 1500 NIS

Daniel's turn | Balance: 1500 NIS
Press Enter to roll
Dice: 2 + 1 = 3 | Landed on: Tiberias
Daniel paid Noa 25 NIS in rent.
Balances: Noa 1425 NIS | Daniel 1475 NIS
```
