# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Conrad Ortega
# November 4, 2026
# File: A7HeroBuilder.py
# Extends A5/A6 with ecception handling, assertions, and tests
# =========================================================
# DEBUG NOTE:
# My level_up function originally returned inside the while loop.
# I found the bug when testing enough XP for multiple level ups.
# I fixed it by moving return outside the loop.

import random

SAVE_FILE = "hero_save.txt"

# Assertions check for programming mistakes, used below to make sure the bonus is above 0.

def roll_damage(weapon, bonus=0):
    assert bonus >= 0, "Bonus cant be negative"
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    while xp_earned >= xp_needed:
        xp_earned -= current_level*100
        current_level += 1
        xp_needed = current_level*100
    else:
        return current_level

# Exceptions handle invalid user input, used here to stop user from putting in wrong number

def get_level():
    while True:
        try:
            level = int(input("Enter a hero level from 1 to 20: "))
            if level < 1 or level >20:
                raise ValueError("Level out of range")
            return level
        except ValueError:
            print("Invalid level. Enter a whole number between 1 to 20.")

def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds cannot be negative")
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")

def average_damage(total,rounds):
    assert total >= 0, "Total damage can not be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0

def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
            name, role, hero_id, email = line.split(".")
    except FileNotFoundError:
        print("No saved hero found, using a guest hero instead")
    except ValueError:
        print("Save file is damaged, using a guest hero instead")
    else:
        hero = {"name": name, "role": role}
    finally:
        print("Guild record check complete.")
    return hero

def run_battle(weapon,bonus,rounds):
    total = 0
    for n in range (1, rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print (f"Round {n}: {message}")
        total += damage
    return total

def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level >  level:
        print(f"LEVEL UP! {hero["name"]} is now {new_level}")
    print("=========================")

def test_average_normal():
    assert average_damage(30,3) == 10

def test_average_zero_rounds():
    assert average_damage(25,0) == 0

def test_average_negative_total():
    raised = False
    try:
        average_damage(-10, 5)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised an Assertion Error"

def test_level_up():
    assert level_up(1,100) == 2 
    assert level_up(1,50) == 1

def run_tests():
    test_average_negative_total()
    test_average_normal()
    test_average_zero_rounds()
    test_level_up()
    print("All tests passed :)")
    print()

def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = {"name": "Guest", "role": "Adventurer"}
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level,total*10)
    print_report(hero, level, rounds, total, average, new_level)

main()
