# Employee Skills Management Using Tuple

skills = ("Python", "Java", "SQL")


# Display Skills
def display_skills():
    print("\nEmployee Skills:")
    for skill in skills:
        print(skill)


# Add Skill
def add_skill():
    global skills

    skill = input("Enter skill to add: ")

    skills = skills + (skill,)

    print("Skill Added Successfully.")


# Insert Skill
def insert_skill():
    global skills

    skill = input("Enter skill to insert: ")
    position = int(input("Enter Position (starting from 1): "))

    skills = skills[:position-1] + (skill,) + skills[position-1:]

    print("Skill Inserted Successfully.")


# Search Skill
def search_skill():
    skill = input("Enter skill to search: ")

    if skill in skills:
        print("Skill Found.")
    else:
        print("Skill Not Found.")


# Main Program
while True:

    print("\n----- Employee Skill Management Using Tuple -----")
    print("1. Display Skills")
    print("2. Add Skill")
    print("3. Insert Skill")
    print("4. Search Skill")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        display_skills()

    elif choice == 2:
        add_skill()

    elif choice == 3:
        insert_skill()

    elif choice == 4:
        search_skill()

    elif choice == 5:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice.") 