# Hero Builder Part 3

## What It Does

This program expands on Hero Builder by introducing exception handling,
assertions, and automated tests. Users enter their hero's level and the
number of rounds fought, and the program simulates a battle. It generates
a report showing total damage, average damage per round, and any level increases.
The program also handles invalid numerical inputs, missing or damaged save files,
and division by zero.

## How to Run

1. Download A7HeroBuilder.py.
2. Open the file using Python 3.12 or newer.
3. Run the program.
4. Enter a hero level between 1 and 20.
5. Enter the number of rounds fought.
6. View the generated battle report.

The program automatically runs its assertion tests before starting the battle simulation. If a valid saved hero is unavailable, it uses a guest character.

## Screenshot

![Hero Builder Part 3 Screenshot](A7HeroBuilderWorking.png)

## Discussion Prompt

**When should code raise an exception, and when should it use an assertion?**

Exceptions should be used when a program encounters an unexpected situation, 
such as invalid user input or a missing file. Assertions are used to check 
whether the code follows the conditions that the programmer expects. Both 
are important in business software because they help identify problems and 
improve reliability. For example, a checkout system should handle an invalid 
payment without crashing.
