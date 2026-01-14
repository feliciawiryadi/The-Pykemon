from enum import Enum

class Element(Enum):
    WATER = 0
    NATURE = 1
    FIRE = 2
    ELECTRICITY = 3

class _Enemy:
    def __init__(self, name:str, element:Element, currentLevel:int):
        self.name = name
        self.element = element
        self.damage = 0
        self.hp = currentLevel * 50

    def calculateDamage(self, move:int):
        damageMatrix = [
            [10, 30, 20, 50],
            [30, 10, 50, 20],
            [50, 20, 10, 30],
            [20, 50, 30, 10]
        ]
        return damageMatrix[self.element.value][move-1]
    
class Squirtle(_Enemy):
    def __init__(self, currentLevel:int):
        super().__init__("Squirtle", Element.WATER, currentLevel)

class Bulbasaur(_Enemy):
    def __init__(self, currentLevel:int):
        super().__init__("Bulbasaur", Element.NATURE, currentLevel)

class Charmander(_Enemy):
    def __init__(self, currentLevel:int):
        super().__init__("Charmander", Element.FIRE, currentLevel)

class Pikachu(_Enemy):
    def __init__(self, currentLevel:int):
        super().__init__("Pikachu", Element.ELECTRICITY, currentLevel)

class Enemy(Enum):
    # todo: not sure if this will work, otherwise it might be bad practice to link this to currentUser to get the currentLevel
    SQUIRTLE = Squirtle
    BULBASAUR = Bulbasaur
    CHARMANDER = Charmander
    PIKACHU = Pikachu