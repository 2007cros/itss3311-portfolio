# Hero Builder Part 2

## What It Does

This program allows users to create a hero while validating their name, ID, 
and email address using regular expressions. The program saves hero information
to a text file and allows users to load their previously saved hero when they run
the program again. Users can also view their hero information, roll for damage,
and level up.

## How to Run

1. Download A6HeroBuilder.py.
2. Open the file using Python 3.
3. Run the program.
4. Create a new hero or load an existing hero.
5. Select an option from the menu.

The program automatically creates a hero_save.txt file to store hero information.

## Screenshot

![Hero Builder Part 2 Screenshot](A6HeroBuilderWorking.png)

## Discussion Prompt

**What is an ETL pipeline and how is it different from an ELT pipeline?**

ETL stands for Extract, Transform, and Load,
which means data is collected and cleaned before being stored.
ELT does this in a different order by storing the data before 
transforming it. My Hero Builder program uses a similar concept 
to ETL because it checks whether the user's information is valid 
before saving it to a file. Businesses use similar processes to
prevent incorrect information from entering their databases.
