#FILE HEADER
# =========================================================
# ITSS 3311 Final Project: Text Adventure Game
# Author: Conrad Ortega
# November 12, 2026
# File: TextAdventureGame.py
# Description: This program is a text adventure game where the 
# player makes choices to navigate through a story with multiple paths 
# and endings
# =========================================================

# AI assistance: ChatGPT was used to help making sure my code was accurate with the rubric

# ---------- Story dictionary ----------

STORY = {
    "start": "Welcome to Accurate Space Simulator! You are an astronaut preparing for a mission to the International Space Station.",
    "briefing": "Mission Control has given you your assignment. You must travel to the ISS and repair damaged equipment.",
    "prelaunch": "Before launching, you must complete your pre-launch checklist. It looks pretty boring.",
    "warning": "During your inspection, you discover a warning in the spacecraft's systems.",
    "launch_problem": "You ignored an important safety check. Your rocket has developed a serious problem before launch.",
    "launch": "The systems are ready! The countdown begins. 3, 2, 1... LIFTOFF!",
    "ascent": "Your rocket is ascending into space when a problem suddenly appears. Mission Control might be able to help.",
    "navigation": "You have reached space, but your navigation screen shows an error. You are traveling in the wrong direction.",
    "wrong_way": "You continued in the wrong direction. You are now drifting farther away from the ISS.",
    "docking": "You have corrected your course and are approaching the ISS. You must carefully control your docking speed.",
    "inside_iss": "You successfully docked with the ISS! Mission Control tells you to prepare for your spacewalk.",
    "spacewalk_prep": "You are getting ready for your spacewalk. You should check your suit and tether before leaving.",
    "forgot_equipment": "You realize you forgot something important. You should return and check your equipment.",
    "spacewalk": "You are now outside the ISS, floating in space. You must secure yourself before beginning repairs.",
    "repair": "You have reached the damaged equipment. Follow the repair instructions carefully to finish your mission."
}

# ---------- Player choices dictionary ----------

CHOICES = {
    "start": [
        ("Begin mission briefing", "briefing")
    ],
    "briefing": [
        ("I'm ready!", "prelaunch")
    ],
    "prelaunch": [
        ("Complete the checklist", "warning"),
        ("Ignore the checklist", "launch_problem")
    ],
    "warning": [
        ("Fix the warning", "launch"),
        ("Ignore the warning", "launch_problem")
    ],
    "launch_problem": [
        ("Abort the mission", "abort"),
        ("Be brave and launch anyway", "launch_failure")
    ],
    "launch": [
        ("Continue with launch", "ascent")
    ],
    "ascent": [
        ("Ask Mission Control for help", "navigation"),
        ("Ask AI for help", "out_of_messages")
    ],
    "navigation": [
        ("Correct your course", "docking"),
        ("Keep going in the wrong direction", "wrong_way")
    ],
    "wrong_way": [
        ("Try correcting your course", "navigation"),
        ("Give up", "quitter")
    ],
    "docking": [
        ("Approach slowly", "inside_iss"),
        ("Approach quickly", "explosion")
    ],
    "inside_iss": [
        ("Prepare for spacewalk", "spacewalk_prep")
    ],
    "spacewalk_prep": [
        ("Check your suit and tether", "spacewalk"),
        ("Skip the equipment check", "forgot_equipment")
    ],
    "forgot_equipment": [
        ("Go back and check equipment", "spacewalk_prep"),
        ("Continue without checking", "satellite")
    ],
    "spacewalk": [
        ("Secure yourself with the tether", "repair"),
        ("Start working without a tether", "satellite")
    ],
    "repair": [
        ("Follow the repair procedure", "success"),
        ("Take a shortcut", "gas_pipe")
    ]
}

# ---------- Possible endings ----------

ENDINGS = {
    "abort": "(1/8) Abort Ending: You aborted the mission before launch. You survived, but your mission is over.",
    "launch_failure": "(2/8) Launch Failure Ending: Your rocket exploded during launch. Mission failed!",
    "out_of_messages": "(3/8) Out of Messages Ending: You didn't pay for premium AI and ran out of messages. Mission failed!",
    "quitter": "(4/8) Quitter Mentality Ending: You gave up mentally and abandoned the mission. You are now stuck in space.",
    "explosion": "(5/8) Explosion Ending: You approached the ISS too quickly and caused an explosion. You took the ISS down with you!",
    "satellite": "(6/8) New Satellite Ending: You forgot to secure yourself and floated away into space. Congratulations, you are now a satellite!",
    "gas_pipe": "(7/8) Gas Pipe Ending: You accidentally punctured a gas pipe and caused an explosion. So close, yet so far!",
    "success": "(8/8) Successful Mission Ending: Congratulations! You successfully repaired the ISS and completed your mission!"
}

choices = []

# ---------- Game functions ----------

def get_name():
    while True:
        name = input("What is your name?: ")
        if name != "":
            return name
        else:
            print("Name cannot be empty. Try again.")

def print_welcome(name):
    print(f'Welcome to "Accurate Space Flight Simulator" text adventure game, {name}')
    print("You will make choices that determine the story and your life in the game.")
    print("Enter the number that corresponds with your choice to continue.")
    print("Goodluck.")
    input("Press Enter to start the game...")

def get_story(path):
    return STORY.get(path, "Story not found.")

def get_choices(path):
    return CHOICES.get(path, [])

def start_game():
    choices.clear()
    path = "start"
    return path

def make_choice(path):
    print()
    print(get_story(path))

    options = get_choices(path)

    for i in range(len(options)):
        print(f"{i + 1}. {options[i][0]}")

    print("0. Go back")
    print("R. Restart game")

    while True:
        answer = input("Enter your choice: ").strip().upper()
        if answer == "R":
            choices.clear()
            return "start"
        
        if answer == "0":
            if len(choices) > 0:
                return choices.pop()
            else:
                print("You cannot go back any further.")
                continue

        try:
            number = int(answer)
            if 1 <= number <= len(options):
                choices.append(path)
                return options[number - 1][1]
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a valid number.")

def play_again():
    while True:
        answer = input("Would you like to play again? (Y/N): ").strip().upper()
        if answer == "Y" or answer == "N":
            return answer
        else:
            print("Invalid input. Please enter Y or N.")

def print_end_message(name, ending):
    print()
    print(f"Mission complete, {name}!")
    print(ENDINGS.get(ending, "Unknown ending."))


# ---------- Main program ----------

def main():
    # Get the player's name
    name = get_name()

    # Display the welcome message
    print_welcome(name)

    # Main game loop
    while True:

        # Start a new game
        current_path = start_game()

        # Keep playing until an ending is reached
        while current_path not in ENDINGS:
            current_path = make_choice(current_path)

        # Display the ending
        print_end_message(name, current_path)

        # Ask the player if they want to play again
        replay = play_again()

        if replay != "Y":
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()