import os, random, time
from Entities.Enemy import Enemies
from Entities.User import User
from Entities.CurrentGame import CurrentGame

# INTRO ---------------------------------------------
def intro() -> CurrentGame:
    input("""
          Welcome to Pykemon.
          
          In this simple game, you are going to battle against 4 pykemons.
          1. Squirtle (water)
          2. Bulbasaur (nature)
          3. Charmander (fire)
          4. Pikachu (electric)
          
          Press ENTER to continue
          """)
    os.system("clear")

    input("""
          The rules are simple, each round you are going to fight against a random pykemon out of the four. 
          
          This games follows elemental reactions that happen in real life, such as :
          Water beats fire
          Nature beats electric
          Fire beats nature
          Electric beats water
          
          Press ENTER to continue
          """)
    os.system("clear")

    newload = input("""
          1. New data 
          2. Load data

          Enter number 1 / 2 : 
          """)
    while newload != "1" and newload != "2":
        newload = input("""
          Please enter numbers 1/2 only.

          Enter number : 
              """)
    os.system("clear")
    match newload:
        case '1': currentGame = createNewData()
        case '2': currentGame = loadData()
    print("You are level", currentGame.getCurrentLevel())
    updateUserFile(currentGame)
    input("Press ENTER to continue.")
    os.system("clear")
    return currentGame

# NEW DATA ------------------------------------------
def createNewData():
    print("What's your name?")
    name = input("Insert name : ")
    filename = "UserFiles/"+name+".txt"
    try :
        f = open(filename, "x")
        currentGame = CurrentGame(User(name, 1))
    except FileExistsError:
        print("Hmm.. it seems like you have played under that name...")
        print("\nOverwrite? \ncareful, overwriting this data means \nyou will lose all progress.")
        cont = input("(y/n) ")
        while cont != "y" and cont != "n":
            print("\nPlease only input letter 'y' or 'n'.")
            cont = input("Enter letter : ")
        match cont:
            case 'y':
                f = open(filename, "w")
                currentGame = CurrentGame(User(name, 1))
            case 'n':
                f = open(filename, "r")
                currentGame = CurrentGame(User(name, int(f.read())))
    f.close()
    return currentGame


# LOAD DATA -----------------------------------------
def loadData():
    name = input("Insert name : ")
    filename = "UserFiles/"+name+".txt"
    try:
        f = open(filename, "r")
        currentGame = CurrentGame(User(name, int(f.read())))
    except:
        input("Name not found. \nPress ENTER to create new file.")
        f = open(filename, "w")
        currentGame = CurrentGame(User(name, 1))
    f.close()
    return currentGame

# UPDATE USER FILE ----------------------------------
def updateUserFile(currentGame: CurrentGame):
    filename = f"UserFiles/{currentGame.getUserName()}.txt"
    with open(filename, "w") as f:
        f.write(str(currentGame.getCurrentLevel()))


# LOADING SCREEN ------------------------------------
def loading():
    print("Damage criteria : \n1. Attacking using the same element as pykemon, \n   base damage = 10 \n2. Attacking using pykemon's elemental counter, \n   base damage (critical) = 50\n3. Other attacks, base damage = 20-30\n\nAll damages scale up according to your level, \nexample : critical hit (50 damage) \nlevel 1 : 50 dmg\nlevel 2 : 100 dmg \nlevel 3 : 150 dmg \net cetera.\n")
    for _ in range(5):
        time.sleep(1)
        print("Loading...")
    input("Press ENTER to continue")
    os.system("clear")
    print("Remember : \nWater beats fire\nNature beats electric\nFire beats nature\nElectric beats water\n")
    
    print("Preparing the arena...")
    time.sleep(2)
    input("Press ENTER to begin the battle.")
    os.system("clear")

def randoming(currentGame:CurrentGame):
    newEnemy = random.choice(Enemies().enemies)
    newEnemy.setCurrentLevel(currentGame.getCurrentLevel())
    currentGame.setCurrentEnemy(newEnemy)

# BATTLE --------------------------------------------
def battle(currentGame:CurrentGame):
    currentEnemy = currentGame.getCurrentEnemy()
    print(f"You are fighting against a {currentEnemy.name} ({currentEnemy.element.name})")

    attacks = ["Water gun", "Poison Ivy", "Dynamite", "Tazer"]
    print(f"\nAttacks:")
    for i in range(len(attacks)):
        print(f"{i+1}. {attacks[i]}")
    print("\nYour HP is", currentGame.getUserHp(), "\n"+currentEnemy.name+"'s HP is", currentEnemy.hp)

    move = input("\n(Please enter numbers only.)\nYour move : ")
    while move != "1" and move != "2" and move != "3" and move != "4":
        print("\nPlease enter numbers 1-4 only.")
        move = input("Your move : ")
    os.system("clear")
    move = int(move)

    damage, commentary = currentGame.currentEnemy.inflictDamage(move)
    currentGame.setUserHp(currentGame.getCurrentLevel() * 15)

    print(f"You used {attacks[move-1]},\n{currentEnemy.name} used basic attack\n")
    for data in commentary:
        print(data)
        time.sleep(0.5)
    input("\nPress ENTER to continue")
    os.system("clear")

    print("Your attack dealt", currentGame.getCurrentLevel()*damage, "damage to", currentEnemy.name+".\nYou lost", currentGame.getCurrentLevel()*15, "HP from", currentEnemy.name+"'s attack. \n\nYour HP :", currentGame.getUserHp(), "\n"+currentEnemy.name+"'s HP :", currentEnemy.hp)
    
    if currentGame.getUserHp() <= 0 :
        print("\n....You died. May you rest in peace.", currentEnemy.name, "lives for one more day.")
    input("Press ENTER to continue")
    os.system("clear")    

# MAIN ----------------------------------------------
if __name__ == "__main__":
    os.system("clear")
    currentGame = intro()
    currentGame.setUserHp(currentGame.getCurrentLevel() * 100)
    loading()
    randoming(currentGame)
    while currentGame.getUserHp() > 0:
        currentEnemy = currentGame.getCurrentEnemy()
        if currentEnemy.hp <= 0:
            print("Oh wait!! \n"+currentEnemy.name, "fainted.\n\nYou won the battle and levelled up! \n\nNow you have more HP and stronger attacks, \nbut so does your enemy. \n\nHP +100")
            input("\nPress ENTER to continue")
            os.system("clear")
            randoming(currentGame)
            currentGame.incrementCurrentLevel()
            updateUserFile(currentGame)
            currentGame.setUserHp(currentGame.getUserHp() + 100)
        battle(currentGame)
    os.system("clear")
    print("That was fun! come again later!")