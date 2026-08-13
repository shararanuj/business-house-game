class Player: # Create Seprate Class 
 def __init__(self, name):
        self.name = name
        self.money = 1000
        self.position = 9
        self.hotel = None
 def move(self,dice,size):
        self.position = (self.position + dice) % size




class Bank:
 def __init__(self):
        self.money = 5000

 def receive(self, amount):
    self.money += amount
 def pay(self,amount):
     self.money -=amount


class Hotel:
    def __init__(self): # Define Seprate Function For Seprate Work.
     self.owner = None
     self.level ="Silver"

    def value(self):
            return {"Silver": 200,"Gold": 300,"Platinum": 500}[self.level]
    def rent(self):
     return {"Silver": 50,"Gold": 150,"Platinum":300} [self.level]

    def upgrade(self):
     if self.level == "Silver":
        self.level = "Gold"
     elif self.level == "Gold":
            self.level = "Platinum"

            

class Game:
    def __init__(self, players, cells):
     self.players = players
     self.cells = cells
     self.bank = Bank()
     self.hotels = {i: Hotel() for i, c in enumerate(cells) if c == "H"}

    def play_turn(self, player, dice):
     player.move(dice, len(self.cells))
     cell = self.cells[player.position]

     if cell =="J":
            player.money -= 150
            self.bank.receive(150)

     elif cell=="L":
        player.money += 200
        self.bank.pay(200)

     elif cell=="H":
            hotel = self.hotels[player.position]
            if hotel.owner is None:
                if player.money >= hotel.value():
                    player.money -= hotel.value()
                    self.bank.receive(hotel.value())
                    hotel.owner = player
                    player.hotel = hotel

            elif hotel.owner == player:
                if hotel.level == "Silver" and player.money >= 100:
                 player.money -= 100
                 self.bank.receive(100)
                 hotel.upgrade()

                elif hotel.level == "Gold" and player.money >= 200:
                    player.money -= 200
                    self.bank.receive(200)
                    hotel.upgrade()

            else:
                rent = hotel.rent()
                player.money -= rent
                hotel.owner.money += rent



cells =["J", "H", "L", "H", "E", "L", "H", "L", "H", "J"] # Cells According To Board 

players = [
        Player("Player-1"),
        Player("Player-2"),
        Player("Player-3")
        ]


game= Game(players, cells)

# 21 Dice Turn 
dice_values = [
    2, 2, 1,
    4, 4, 2,
    4, 4, 2,
    2, 2, 1,
    4, 4, 2,
    4, 4, 2,
    2, 2, 1
    ]

for i, dice in enumerate(dice_values): # Play use Enumerate Function For Store Data Key And Value Form
    player = players[i % len(players)]
    game.play_turn(player, dice)


# use for loop For Final Result 
for player in players:
    asset = player.hotel.value() if player.hotel else 0
    print(
        player.name,"has total money",
        player.money,"and asset of amount:",
        asset
    )

print("Balance at Bank:", game.bank.money)

# Final Output :- 
# Player-1 has total money 1100 and asset of amount: 500
# Player-2 has total money 600 and asset of amount: 0
# Player-3 has total money 1150 and asset of amount: 0
# Balance at Bank: 5150
