class Character:
    def __init__(self, name):
        self.name = name
        self.health = 100

    def shoot(self, other):
        other.health -= 20
        print(self.name, "shoots",)

    def heal(self):
        self.health += 15
        if self.health > 100:
            self.health = 100
        print(self.name, "heals")

player1 = Character("Player1")
player2 = Character("Player2")

while player1.health > 0 and player2.health > 0:

    print("\nPlayer1 health:", player1.health)
    print("Player2 health:", player2.health)

    action = input("Player1 (shoot/heal): ")

    if action == "shoot":
        player1.shoot(player2)
    elif action == "heal":
        player1.heal()

    if player2.health <= 0:
        break

    action = input("Player2 (shoot/heal): ")

    if action == "shoot":
        player2.shoot(player1)
    elif action == "heal":
        player2.heal()

print("\nGame Over")

if player1.health > 0:
    print("Player1 wins")
else:
    print("Player2 wins")