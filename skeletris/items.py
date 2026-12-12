class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

class Potion:
    def __init__(self, heal_amount):
        self.heal_amount = heal_amount
    
    def use(self, player):
        player.health = min(
            player.max_health,
            player.health + self.heal_amount
        )