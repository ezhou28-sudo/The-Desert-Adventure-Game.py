"""
Program discrption: This is a advanture game I created. In the advanture you will meet different kind of random events, 
random people , enemies.
"""
#This is the backgroung story settting
print("2 days ago. You were on a flight to Byzantium, but an unexpcted plane crash happend")
print("You woke up in a uninhabited desert, you see no signs of life and the wreckage of the plane")
print("You don't want to die here, you decide to survive and escape this terrifying desert")
#This code will collect information and preference of the user
name=str(input("Please enter you name: "))
difficulty = int(input("Please enter the difficulty you prefered (1 for easy mode)(2 for hard mode) "))
def greet_player(name):
    """
    This function greets the player.
    It does not change any game variables or logic.
    """
    print("[System Message] Hello, "+name +" Good luck on your adventure.\n")
greet_player(name)
#The start of the advanture
import random

# The first random event-- the black package
print("You walk for a while and see something half-buried in the sand — a black package.")
open_pkg = input("Do you want to open it? (yes/no): ")

if open_pkg == "yes":
    coins = 5 if difficulty == 1 else 3
    print("You open the package and find" + str(coins) + "ancient coins inside!")
else:
    coins = 2 if difficulty == 1 else 1
    print("You leave the package and continue walking. Later, you find " +coins +" ancient coins in the sand.")

# Player met with the desert gambler
print("A man riding a camel approaches you. He smiles and says:")
print("Want to try your luck, traveler? Flip a coin, win double or lose your bet!")

print("\nA man riding a camel approaches you. He smiles and says:")
print('"Want to try your luck, traveler? Flip a coin — win double or lose your bet!"')

while True:
    if coins <= 0:
        print("You have no coins left. The merchant shakes his head and rides away.")
        break
    print("You currently have " +str(coins)+ "coins.")
    gamble = input("Do you want to gamble? (yes/no): ")

    if gamble == str("no"):
        print("You decide to stop gambling and continue your journey.")
        break

    print("The merchant flips a coin high into the air...")
    outcome = random.choice(["heads", "tails"])
    print("The coin lands on... "+outcome+"!")

    if outcome == "heads":
        coins += 4
        print("You win! The merchant grins and hands you coins.")
    else:
        coins -= 1
        print("You lose! The merchant pockets your coin and laughs softly.")

if coins <= 0:
    print("You have no coins left. The merchant rides away, leaving you alone.")

# The store in the desert
print("You find a small merchant's store in the desert.")
print("Items for sale:")
print("1. Water bottle (2 coins)")
print("2. Revolver (6 coins)")
print("3. Leave")
water=0
while True:
    print("You currently have "+str(coins)+" coins and "+str(water)+ "water bottles.")
    shop_choice = input("What will you buy? (1/2/3): ")
    if shop_choice == "1":
        if coins >= 2:
            coins -= 2
            water += 1
            print("You bought a bottle of water.")
        else:
            print("Not enough coins.")
    elif shop_choice == "2":
        if coins >= 6:
            coins -= 6
            revolver = True
            print("You bought a revolver .")
        else:
            print("Not enough coins.")
    elif shop_choice == "3":
        break
    else:
        print("Invalid choice.")
print("You leave the store and continue your journey...")

#thirst_needed
alive= True
thirst_needed = 1 if difficulty == 1 else 2
print("The heat is unbearable. You start feeling thirsty.")
print("You need "+str(thirst_needed)+" bottle(s) of water to survive.")

if water >= thirst_needed:
    water -= thirst_needed
    print("You drink the water and recover your strength.")
else:
    print("You don't have enough water... Your Died.")
    alive = False

# Met with the bandits
if alive:
    print("You keep walking and suddenly hear voices — desert bandits!")
    print("They block your path, demanding your money.")
    print("You have "+str(coins)+" coins left.")
    bandit_choice = input("Do you want to give half your coins or fight? (surrender/fight): ")
    
    if bandit_choice == "surrender":
        if coins % 2 == 0:
            lost = coins // 2
        else:
            lost = (coins // 2) + 1
        print("You hand over" + str(lost) + "coins. The bandits laugh and ride away.")
    elif bandit_choice == "fight":
        if revolver:
            print("You pull the revolver and fight bravely. You killed the bandits")
            # thirthty needed
            print("But the fight drains your energy. You feel extremely thirsty again.")
            if water >= thirst_needed:
                water -= thirst_needed
                print("You drink the water and recover your strength.")
            else:
                print("You have no water left... You died.")
                alive = False
        else:
            print("You have no weapon! The bandits overpower you. You died.")
            alive = False

# The end
if alive:
    print("You survive the day, "+name+". The desert is harsh, but your will is stronger.")
    print("Remaining coins: "+str(coins)+", Water: " +str(water))
else:
    print("Game Over. The desert claimed your life.")
