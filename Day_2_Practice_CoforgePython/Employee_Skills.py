# Employee Skill Management System Using Functions

skills = []


def display_skills():
    if len(skills) == 0:
        print("No skills available.")
    else:
        print("Employee Skills:", skills)


def add_skill():
    skill = input("Enter skill to add: ")
    skills.append(skill)
    print("Skill Added Successfully.")


def insert_skill():
    skill = input("Enter skill to insert: ")
    position = int(input("Enter position (starting from 1): "))
    skills.insert(position - 1, skill)
    print("Skill Inserted Successfully.")


def update_skill():
    old_skill = input("Enter skill to update: ")

    if old_skill in skills:
        new_skill = input("Enter new skill: ")
        skills.remove(old_skill)
        skills.append(new_skill)
        print("Skill Updated Successfully.")
    else:
        print("Skill Not Found.")


def delete_skill():
    skill = input("Enter skill to delete: ")

    if skill in skills:
        skills.remove(skill)
        print("Skill Deleted Successfully.")
    else:
        print("Skill Not Found.")


def search_skill():
    skill = input("Enter skill to search: ")

    if skill in skills:
        print("Skill Found.")
    else:
        print("Skill Not Found.")


def count_skill():
    skill = input("Enter skill to count: ")
    print("Count =", skills.count(skill))


def sort_skills():
    skills.sort()
    print("Skills Sorted.")
    print(skills)


def reverse_skills():
    skills.reverse()
    print("Skills Reversed.")
    print(skills)

def display_skills_enumerate():
    if len(skills) == 0:
        print("No skills available.")
    else:
        print("Employee Skills:")
        for index, skill in enumerate(skills, start=1):
            print(f"{index}. {skill}")


# Main Program

while True:

    print("\n----- Employee Skill Management System -----")
    print("1. Display skills of employees")
    print("2. Add skills of employees")
    print("3. Insert skills of employees")
    print("4. Update skills of employees")
    print("5. Delete skills of employees")
    print("6. Search skills of employees")
    print("7. Count skills of employees")
    print("8. Sort skills of employees")
    print("9. Reverse skills of employees")
    print("10. Copy skills of employees")
    print("11. Clear skills of employees")
    print("12. Display skills by enumerate")
    print("13. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        display_skills()

    elif choice == 2:
        add_skill()

    elif choice == 3:
        insert_skill()

    elif choice == 4:
        update_skill()

    elif choice == 5:
        delete_skill()

    elif choice == 6:
        search_skill()

    elif choice == 7:
        count_skill()

    elif choice == 8:
        sort_skills()

    elif choice == 9:
        reverse_skills()

    elif choice == 11:
        skills.clear()
        print("Skills Cleared Successfully.")

    elif choice == 12:
        display_skills_enumerate()

    elif choice == 13:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice.")


# enumerate() function is used to iterate over a list and get both the index and the value of each item in the list. It returns an enumerate object, which can be converted into a list of tuples, where each tuple contains the index and the corresponding value from the original list. This is useful when you need to keep track of the position of items while iterating through them. 
