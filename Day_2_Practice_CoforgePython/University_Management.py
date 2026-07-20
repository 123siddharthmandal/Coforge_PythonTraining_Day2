# University Management System

universities = {}


# Add University
def add_university():

    key = input("Enter University Key: ")

    if key in universities:
        print("Key already exists.")
        return

    name = input("Enter University Name: ")

    if name == "":
        print("University Name cannot be empty.")
        return

    universities[key] = {
        "University Name": name,
        "Students": []
    }

    print("University Added Successfully.")


# Add Student
def add_student():

    key = input("Enter University Key: ")

    if key not in universities:
        print("University Key Not Found.")
        return

    roll = input("Enter Roll Number: ")

    # Duplicate Roll Number Check
    for student in universities[key]["Students"]:
        if student["Roll No"] == roll:
            print("Roll Number already assigned.")
            return

    name = input("Enter Student Name: ")

    if name == "":
        print("Student Name cannot be empty.")
        return

    course = input("Enter Course: ")

    if course == "":
        print("Course cannot be empty.")
        return

    student = {
        "Roll No": roll,
        "Name": name,
        "Course": course
    }

    universities[key]["Students"].append(student)

    print("Student Added Successfully.")


# View Students
def view_students():

    key = input("Enter University Key: ")

    if key not in universities:
        print("University Key Not Found.")
        return

    print("\nUniversity :", universities[key]["University Name"])

    if len(universities[key]["Students"]) == 0:
        print("No Students Found.")
        return

    for student in universities[key]["Students"]:
        print("-----------------------")
        print("Roll No :", student["Roll No"])
        print("Name    :", student["Name"])
        print("Course  :", student["Course"])


# Search Student
def search_student():

    key = input("Enter University Key: ")

    if key not in universities:
        print("University Key Not Found.")
        return

    roll = input("Enter Roll Number: ")

    found = False

    for student in universities[key]["Students"]:

        if student["Roll No"] == roll:
            print("\nStudent Found")
            print("Roll No :", student["Roll No"])
            print("Name    :", student["Name"])
            print("Course  :", student["Course"])
            found = True
            break

    if found == False:
        print("Student Not Found.")


# Main Program
while True:

    print("\n===== University Management System =====")
    print("1. Add University")
    print("2. Add Student")
    print("3. View Students")
    print("4. Search Student")
    print("5. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_university()

    elif choice == 2:
        add_student()

    elif choice == 3:
        view_students()

    elif choice == 4:
        search_student()

    elif choice == 5:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice.")