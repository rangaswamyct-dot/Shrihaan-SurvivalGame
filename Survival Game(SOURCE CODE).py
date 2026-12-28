# This game is developed by: Shrihaan, 2026


import os
import random
import time


# Ask a question and turn the answer into lowercase, so capital letters work too
def ask(question):
    return input(question).strip().lower()


def play_game():
    name = input("What is your name?")
    print(f"Hello, {name}!")

    choice1 = ask("There is a zombie. Do you want to fight or run away? ")

    if choice1 == "fight":
        print("You killed the zombie. You got a carrot and a potato")

    elif choice1 == "run away":
        print("You ran away.")
    else:
        print("You Died!.")
        return "died"

    for i in range(1, 10):

        randomChoice = random.randint(1, 6)

        if randomChoice == 1:
            choice1 = ask("There is a zombie. Do you want to fight or run away? ")
            if choice1 == "fight":
                print("You killed the zombie. You got a carrot and a potato")
            elif choice1 == "run away":
                print("You ran away and took no damage.")
            else:
                print("You Died!.")
                return "died"

        elif randomChoice == 2:
            choice2 = ask("There is a stalker. Do you want to fight, run away, or hide? ")
            if choice2 == "fight":
                print("You killed the stalker. You got some leaves and a stick")
            elif choice2 == "run away":
                print("You ran away and took no damage.")
            elif choice2 == "hide":
                print("You hid and survived, but took 20 HP of damage.")
            else:
                print("You Died!.")
                return "died"

        elif randomChoice == 3:
            choice3 = ask("There is a village. Do you want to run away, or use an item? ")
            if choice3 == "item":
                print("You ate a carrot. You are now full HP and went inside the village")
            elif choice3 == "run away":
                print("You ran away .")
            elif choice3 == "use item":
                print("You used an item and went inside")
            else:
                print("You ran away.")

            choice3_5 = ask("There is a village house. Do you want to loot it, run away, or use an item? ")
            if choice3_5 == "loot":
                print("You looted the house. You now have 20 rubies, 3 pieces of bread, and 2 pieces of cooked chicken.")
            elif choice3_5 == "run away":
                print("You ran away .")
            elif choice3_5 == "use item":
                print("You used an item and went inside")
            else:
                print("You ran away.")

        elif randomChoice == 4:
            choice4 = ask("There is a stone ruin. Do you want to run away, or use an item, or enter? ")
            if choice4 == "item":
                print("You ate a carrot. You are now full HP and went inside the ruin.")
                print("You found some treasure containing 30 rubies.")
                print("but a trap was triggered and an arrow went flying at you and you took 15 HP of damage.")
            elif choice4 == "run away":
                print("You ran away .")
            elif choice4 == "enter":
                print("You entered the stone ruin.")
                print("You found some treasure containing 30 rubies.")
                print("but a trap was triggered and an arrow went flying at you and you took 15 HP of damage.")
            else:
                print("You ran away.")

        if randomChoice == 5:
            choice5 = ask("There is a ghost. Do you want to fight or run away? ")
            if choice5 == "fight":
                print("You killed the ghost. You got a haunted amulet.")
            elif choice5 == "run away":
                print("You ran away and took no damage.")
            else:
                print("You Died!.")
                return "died"

            choice5_1 = ask("There is a ruin. there is a slot for the haunted amulet. do you want to run away, or use an item? ")
            if choice5_1 == "item":
                print("You used the haunted amulet and went inside")
            elif choice5_1 == "run away":
                print("You ran away .")
            elif choice5_1 == "use item":
                print("You used the haunted amulet and went inside")
            else:
                print("You ran away.")

            choice5_2 = ask("You are inside the ruin. There is a chest. do you want to run away, or use an item, or open the chest? ")
            if choice5_2 == "item":
                print("You ate a carrot. You are now full HP and opened the chest")
                print("You Got A Diamond Sword!!!")
                print("You now have double the damage!")
            elif choice5_2 == "run away":
                print("You ran away .")
            elif choice5_2 == "open":
                print("You Got A Diamond Sword!!!")
            else:
                        print("You ran away.")

        if randomChoice == 6:
            choice6 = ask("There is a tree. Do you want to chop it or run away? ")
            if choice6 == "chop":
                print("You chopped the tree. You got some wood and a stick.")
            elif choice6 == "run away":
                print("You ran away and took no damage.")
            elif choice6 == "chop it":
                print("You chopped the tree. You got some wood and a stick.")
            else:
                print("You Died!.")
                return "died"

            choice6_5 = ask("Do you want to craft a bed? Yes or No. ")
            if choice6_5 == "yes":
                print("You crafted a bed and are now rested.")
                print("It is now morning.")
            elif choice6_5 == "no":
                print("You decided not to craft a bed.")
            else:
                print("You decided not to craft a bed.")

    return "finished"


# If the player dies, clear all the text and start again from the beginning
while play_game() == "died":
    time.sleep(1)  # leave "You Died!" on screen for a moment
    os.system("cls")


input("Press Enter to exit")