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
        self.currentLevel = 1
        self.hp = 0

    def setCurrentLevel(self, currentLevel:int):
        self.currentLevel = currentLevel
        self.hp = currentLevel * 50

    def inflictDamage(self, move:int) -> tuple[int,list[str]]:
        damageMatrix = [
            [10, 30, 20, 50],
            [30, 10, 50, 20],
            [50, 20, 10, 30],
            [20, 50, 30, 10]
        ]
        commentaryList = [
            ["POW !","SPLASH !!", "WHOOOSH !!!"],
            ["POW !", "EARTH GRUMBLING..", "BOOM !!!"],
            ["POW !", "FIRE CRACKLING..", "FWOOSH !!!"],
            ["POW !", "POOF !!", "BZZZZZ !!!"]
        ]

        damage, commentary = damageMatrix[self.element.value][move-1], commentaryList[move-1]
        self.hp = max(self.hp - self.currentLevel * damage, 0)

        match damage:
            case 10:
                commentary.append("\nWEAK")
            case 20:
                commentary.append("\nSTRONG !")
            case 30:
                commentary.append("\nPOWERFUL !!")
            case 50:
                commentary.append("\nCRITICAL !!!")
    
        return (damageMatrix[self.element.value][move-1], commentary)
    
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
    