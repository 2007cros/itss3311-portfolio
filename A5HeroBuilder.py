# FILE HEADER
#=========================================
# ITSS 3311 - Assignment 5: Hero Builder
# Conrad Ortega
# October 3, 2026
# File: HeroBuilder.py
#=========================================

import random

#Code below is lists used to save information to

hero_name = ["Blank"]
hero_exp = [0]
hero_roll = ["Blank"]
hero_level = [1]
hero_health = [100]
hero_weapon = ["None"]

#Code below allows user to create hero name/class

def create_hero(name, role="Warrior"):
    return f"{name} the {role} enters the realm!"

#Code below randomizes damage, makes sure it doesnt go negative, and prints damage statement

def roll_damage(weapon, bonus=0):
    damage = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    total_damage = damage + bonus
    if total_damage < 0:
        total_damage = 0
    print(f"{weapon} deals {damage} + {bonus} = {total_damage} damage!")
    return total_damage

#Code below randomizes the bonus damage option

def get_bonus_damage():
    bonus = random.choice([-3, -2, -1, 0, 1, 2, 3, 4, 5])
    return bonus

#Code below randomizes enemy damage

def enemy_damage():
    damage = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    return damage

#Code below randomizes heal amout while making sure player health doesnt go above 100

def hero_random_heal():
    random_health = random.choice([10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30])
    old_health = hero_health[0]
    hero_health[0] += random_health
    if hero_health[0] > 100:
        hero_health[0] = 100
    actual_healing = hero_health[0] - old_health
    return actual_healing

#Code below allows user to level up/fail to level up, and will level up user as many times as possible with the XP they have.

def level_up():
    xp_needed = hero_level[0] * 10
    if hero_exp[0] < xp_needed:
        return f"You don't have enough XP. You need {xp_needed}, but you only have {hero_exp[0]}."
    while hero_exp[0] >= xp_needed:
        hero_exp[0] -= xp_needed
        hero_level[0] += 1
        print(f"You leveled up! You are now level {hero_level[0]}!")
        xp_needed = hero_level[0] * 10
    return f"You are now level {hero_level[0]} and have {hero_exp[0]} XP left."

#Code below is the entire fight sequence with checks to make sure health doesnt go negative/enemy or player died when health = 0

def fight_enemy():
    enemy_health = 50
    print("\nA evil troll appears!")
    print("Enemy Health: 50")
    while enemy_health > 0 and hero_health[0] > 0:
        print("\n---------------------")
        print(f"Your Health: {hero_health[0]}")
        print(f"Enemy Health: {enemy_health}")
        print("---------------------")
        input("Press ENTER to attack: ")
        choice_bonus = input("Would you like to roll for bonus damage? (-3 -> 5) (Y/N): ")
        if choice_bonus.upper() == "Y":
            bonus = get_bonus_damage()
            print(f"Your bonus damage is: {bonus}")
        elif choice_bonus.upper() == "N":
            bonus = 0
            print("No bonus damage selected.")
        else:
            bonus = 0
            print("Invalid option. Using no bonus damage.")
        damage = roll_damage(hero_weapon[0], bonus)
        enemy_health -= damage
        if enemy_health < 0:
            enemy_health = 0
        print(f"Enemy has {enemy_health} health remaining.")
        if enemy_health <= 0:
            print("\nYou defeated the enemy!")
            xp_gained = random.choice([10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30])
            hero_exp[0] += xp_gained
            print(f"You gained {xp_gained} XP!")
            print(f"You now have {hero_exp[0]} XP.")
            heal_choice = input("Would you like to heal after the fight? (Y/N): ")
            if heal_choice.upper() == "Y":
                healed = hero_random_heal()
                print(f"You recovered {healed} health.")
                print(f"Current Health: {hero_health[0]}/100")
            else:
                print("You chose not to heal.")
            return
        damage_taken = enemy_damage()
        hero_health[0] -= damage_taken
        if hero_health[0] < 0:
            hero_health[0] = 0
        print(f"\nThe enemy attacks you for {damage_taken} damage!")
        print(f"You have {hero_health[0]} health remaining.")
        if hero_health[0] <= 0:
            print("\nYou have been defeated!")
            print("GAME OVER")
            return


#Code below starts the game and provides option menu

playing = True

while playing:

    print("\n===== MAIN MENU =====")
    print("1) Create a Hero")
    print("2) Fight Enemy")
    print("3) Level Up")
    print("4) Check Stats")
    print("Q) Quit")

    choice = input("Choose an option: ")


    if choice == "1":
        name = input("What would you like to name your hero?: ")
        hero_name[0] = name
        name_response = input("Use default role (Warrior)? (Y/N): ")
        if name_response.upper() == "Y":
            hero_roll[0] = "Warrior"
        elif name_response.upper() == "N":
            role = input("Choose what class you would like to play: ")
            hero_roll[0] = role
        else:
            print("Invalid option. Using default role.")
            hero_roll[0] = "Warrior"
        weapon = input("Choose your hero's weapon: ")
        hero_weapon[0] = weapon
        print(create_hero(hero_name[0], hero_roll[0]))
        print(f"Weapon equipped: {hero_weapon[0]}")

    elif choice == "2":
        if hero_name[0] == "Blank":
            print("You need to create a hero first!")
        else:
            fight_enemy()
            if hero_health[0] <= 0:
                playing = False

    elif choice == "3":
        print(level_up())

    elif choice == "4":
        print("\n===== HERO STATS =====")
        print(f"Hero Name: {hero_name[0]}")
        print(f"Hero Role: {hero_roll[0]}")
        print(f"Hero Weapon: {hero_weapon[0]}")
        print(f"Hero Level: {hero_level[0]}")
        print(f"Hero EXP: {hero_exp[0]}")
        print(f"Hero Health: {hero_health[0]}/100")

    elif choice.upper() == "Q":
        print("Farewell, Adventurer!")
        playing = False

    else:
        print("Invalid option.")