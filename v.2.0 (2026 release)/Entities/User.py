class User:
    def __init__(self, name:str, currentLevel:int):
        self.name = name
        self.currentLevel = currentLevel
        self.hp = currentLevel * 100