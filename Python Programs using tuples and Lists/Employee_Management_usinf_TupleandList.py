# Employee Tuple
employee = (
    101,
    "Gaurav Joshi",
    "AI Developer",
    ["Payroll System", "HR Portal"]
)

# Function to view employee details
def view_employee():
    print("\n----- Employee Details -----")
    print("Employee ID :", employee[0])
    print("Employee Name :", employee[1])
    print("Department :", employee[2])
    print("Assigned Projects :")
    for project in employee[3]:
        print(project)

# Function to add a project
def add_project():
    project = input("Enter Project Name : ")

    if project in employee[3]:
        print("Project already assigned.")
    else:
        employee[3].append(project)
        print("Project added successfully.")

# Function to remove a project
def remove_project():
    project = input("Enter Project Name : ")

    if project in employee[3]:
        employee[3].remove(project)
        print("Project removed successfully.")
    else:
        print("Project not found.")

# Function to search a project
def search_project():
    project = input("Enter Project Name : ")

    if project in employee[3]:
        print("Project Assigned.")
    else:
        print("Project Not Assigned.")

# Function to count projects
def total_projects():
    print("Total Projects :", len(employee[3]))

# Function to display projects alphabetically
def display_sorted_projects():
    print("\nProjects in Alphabetical Order:")
    sorted_projects = sorted(employee[3])

    for project in sorted_projects:
        print(project)

# Main Menu
while True:

    print("\n========== Employee Project Management ==========")
    print("1. View Employee Details")
    print("2. Add New Project")
    print("3. Remove Project")
    print("4. Search Project")
    print("5. Display Total Number of Projects")
    print("6. Display Projects Alphabetically")
    print("7. Exit")

    choice = int(input("Enter your choice : "))

    if choice == 1:
        view_employee()

    elif choice == 2:
        add_project()

    elif choice == 3:
        remove_project()

    elif choice == 4:
        search_project()

    elif choice == 5:
        total_projects()

    elif choice == 6:
        display_sorted_projects()

    elif choice == 7:
        print("Application Closed.")
        break

    else:
        print("Invalid Choice! Please try again.")