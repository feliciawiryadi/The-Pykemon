from Entities.User import User
from Entities.Enemy import Enemy

class CurrentGame:
    def __init__(self, user:User, enemy=None):
        self.user = user
        self.currentEnemy = enemy

    def getUserHp(self) -> int:
        return self.user.hp
    
    def setUserHp(self, newHp:int) -> None:
        self.user.hp = newHp
    
    def getUserName(self) -> str:
        return self.user.name
    
    def getCurrentLevel(self) -> int:
        return self.user.currentLevel
    
    def incrementCurrentLevel(self) -> None:
        self.user.currentLevel += 1

    def getCurrentEnemy(self) -> Enemy | None:
        return self.currentEnemy
    
    def setCurrentEnemy(self, enemy:Enemy) -> None:
        self.currentEnemy = enemy