health = 100
backpack = []

print('--- TOP GUN: DESERT SURVIVAL ---')
print('Your F-22 Raptor was damaged. You are in the desert.')


print('\nSCENE 1: The Crash Site')
print('1. Go to the crashed jet for supplies.')
print('2. Walk away into the desert.')

while True:
    choice1 = input('Enter 1 or 2: ')
    if choice1 == '1':
        print('You found a pistol! Weapon acquired!')
        backpack.append('pistol')  
        break
    elif choice1 == '2':
        print('It is hot. You lost 20 HP from dehydration.')
        health -= 20
        break
    else:
        print('Wrong button! Enter 1 or 2.')


print(f'\nSCENE 2: The Enemy Drone! (Your Health: {health} HP)')

if 'pistol' in backpack:
    print('You have a pistol! You easily shot down the drone. You are safe!')
else:
    print('You are unarmed! You had to run away. The drone hit you! You lost 50 HP')
    health -= 50  


if health > 0:


    print(f'\nSCENE 3: The Desert Trader (Your Health: {health} HP)')
    print("The trader says: 'I will give you a MAP if you give me your PISTOL.'")
    print("1. Trade your pistol for the map.")
    print("2. Keep your pistol and walk away.")

    while True:
        choice2 = input("Enter 1 or 2: ")
        if choice2 == "1":
            if "pistol" in backpack:
                print("You traded the pistol. You acquired a MAP!")
                backpack.remove("pistol")  
                break
            else:
                print("You don't have a pistol to trade! The trader walks away.")
                break
        elif choice2 == "2":
            print("You decided to keep your weapon. Safe travels!")
            break
        else:
            print("Wrong button! Enter 1 or 2.")


    print("\nSCENE 4: The Path Forward")

  
    if "map" not in backpack:
        print("You don't have a map. You are wandering blindly through the desert...")
        print("Suddenly, you find an Abandoned Hospital!")

      
        if "pistol" in backpack:
            print("You enter carefully with your PISTOL ready. You hear strange noises...")
            print("A wild desert wolf attacks you! But you shot it down easily.")
            print("You safely search the rooms, find medical supplies, and recover 50 HP!")
            health += 50
        else:
            print("You enter unarmed. A wild desert wolf attacks you and bites your leg! (-20 HP)")
            health -= 20
            print("After running away, you hide in a room, find a medkit, and recover 50 HP.")
            health += 50

        
        if health > 100:
            health = 100
        print(f"🏥 Hospital results! Your Health is now: {health} HP.")

   
    else:
        print("You open your MAP. It shows a crossroads ahead: Left or Right.")
        print("1. Go LEFT.")
        print("2. Go RIGHT.")

        while True:
            choice3 = input("Enter 1 or 2: ")
            if choice3 == "1":
                print("☠️ You went LEFT... The map was a trap! You walked straight into a minefield!")
                health = 0
                break
            elif choice3 == "2":
                print("✨ You went RIGHT! The map led you straight to an American military outpost!")
                print("You are rescued! Mission Successful!")
                break
            else:
                print("Wrong button! Enter 1 or 2.")


print('\n--- GAME OVER ---')
if health > 0:
    print(f'CONGRATULATIONS! You survived with {health} HP!')
    print(f'Your final inventory: {backpack}')
else:
    print('You died in the desert. Mission failed.')
