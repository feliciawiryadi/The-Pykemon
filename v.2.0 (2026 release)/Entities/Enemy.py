from enum import Enum

class Element(Enum):
    WATER = 0
    NATURE = 1
    FIRE = 2
    ELECTRICITY = 3

class Enemy:
    def __init__(self, name:str, element:Element):
        self.name = name
        self.element = element
        self.damage = 0
        self.hp = 0

    def setCurrentLevel(self, currentLevel:int):
        self.hp = currentLevel * 50

    def calculateDamage(self, move:int):
        damageMatrix = [
            [10, 30, 20, 50],
            [30, 10, 50, 20],
            [50, 20, 10, 30],
            [20, 50, 30, 10]
        ]
        return damageMatrix[self.element.value][move-1]
    
class Squirtle(Enemy):
    def __init__(self):
        super().__init__("Squirtle", Element.WATER)

class Bulbasaur(Enemy):
    def __init__(self):
        super().__init__("Bulbasaur", Element.NATURE)

class Charmander(Enemy):
    def __init__(self):
        super().__init__("Charmander", Element.FIRE)

class Pikachu(Enemy):
    def __init__(self):
        super().__init__("Pikachu", Element.ELECTRICITY)

class Enemies:
    def __init__(self):
        self.enemies = [
            Squirtle(),
            Bulbasaur(),
            Charmander(),
            Pikachu()
        ]
    