# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Conrad Ortega
# October 12, 2026
# File: A6HeroBuilder.py
# =========================================================

import re
import random

# Functions from Assignment 5
def create_hero(name, role="Warrior"):
    return f"{name} the {role} has entered the realm!"

def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

# Checks if the name contains only letters and spaces
def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))

# Checks if the ID has exactly 3 letters and 3 numbers
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}\d{3}", code))

# Checks if the email follows a standard format
def is_valid_email(email):
    return bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email))

loaded = False

try:
    with open("hero_save.txt", "r") as f:
        line = f.read()
    choice = input("Saved hero found. Load it? (Y/N): ")
    if choice.upper() == "Y":
        name, role, hero_id, email = line.split(",")
        print(f"Welcome back, {name} the {role}!")
        loaded = True
except FileNotFoundError:
    print("No saved hero found. Let's create one!")

# Create/Validate hero
if loaded == False:

    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only.")
        name = input("Enter hero name: ")
    
    hero_id = input("Enter hero ID (e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid ID -- use 3 letters and 3 numbers.")
        hero_id = input("Enter hero ID: ")
    
    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email. Try again.")
        email = input("Enter guild email: ")

    use_default = input("Use default role (Warrior)? (Y/N): ")
    if use_default.upper() == "Y":
        role = "Warrior"
        print(create_hero(name))
    else:
        role = input("Enter role: ")
        print(create_hero(name, role))

    # Save the hero information separated by commas
    with open("hero_save.txt", "w") as f:
        f.write(f"{name},{role},{hero_id},{email}")
    print("Hero saved!")

playing = True
level = 1

while playing:
    print("\n---- HERO BUILDER ----")
    print("1) View Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ")
    if choice == "1":
        print(f"\nHero: {name}")
        print(f"Role: {role}")
        print(f"Hero ID: {hero_id}")
        print(f"Guild Email: {email}")
        print(f"Level: {level}")
    elif choice == "2":
        weapon = input("Enter weapon: ")
        use_default = input("Use default bonus (0)? (Y/N): ")
        if use_default.upper() == "Y":
            total, message = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            total, message = roll_damage(weapon, bonus)
        print(message)
    elif choice == "3":
        use_default = input("Use default XP gain (50)? (Y/N): ")
        if use_default.upper() == "Y":
            new_level = level_up(level)
        else:
            xp = int(input("Enter XP earned: "))
            new_level = level_up(level, xp)
        if new_level > level:
            level = new_level
            print(f"Leveled up! Now level {level}.")
        else:
            print(f"Not enough XP to level up. Still level {level}.")
    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False
    else:
        print("Invalid option. Try again.")