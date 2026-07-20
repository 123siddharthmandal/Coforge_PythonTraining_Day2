# Employee Project Management System (Tuple + List)

employees = []

# ---------------------- Add Employee ----------------------
def add_employee():

    emp_id = int(input("Enter Employee ID : "))

    # Check if Employee ID already exists
    for emp in employees:
        if emp[0] == emp_id:
            print("Employee ID already exists.")
            return

    name = input("Enter Employee Name : ")
    department = input("Enter Department : ")

    n = int(input("Enter Number of Projects : "))

    project_list = []

    for i in range(n):
        project = input("Enter Project Name : ")
        project_list.append(project)

    employee = (emp_id, name, department, project_list)

    employees.append(employee)

    print("Employee Added Successfully.")


# ---------------------- View All Employees ----------------------
def view_employees():

    if len(employees) == 0:
        print("No Employee Records Found.")
        return

    print("\n----------- Employee Details -----------")

    for emp in employees:
        print("Employee ID :", emp[0])
        print("Name        :", emp[1])
        print("Department  :", emp[2])

        print("Projects    : ", end="")
        for i in range(len(emp[3])):
            if i == len(emp[3]) - 1:
                print(emp[3][i])
            else:
                print(emp[3][i], end=", ")

        print("---------------------------------------")


# ---------------------- Assign Project ----------------------
def assign_project():

    emp_id = int(input("Enter Employee ID : "))
    found = False

    for emp in employees:

        if emp[0] == emp_id:
            found = True

            project = input("Enter New Project Name : ")

            if project in emp[3]:
                print("Project already assigned.")
            else:
                emp[3].append(project)
                print("Project Assigned Successfully.")

            break

    if found == False:
        print("Employee not found.")


# ---------------------- Remove Project ----------------------
def remove_project():

    emp_id = int(input("Enter Employee ID : "))
    found = False

    for emp in employees:

        if emp[0] == emp_id:

            found = True

            project = input("Enter Project Name : ")

            if project in emp[3]:
                emp[3].remove(project)
                print("Project Removed Successfully.")
            else:
                print("Project Not Found.")

            break

    if found == False:
        print("Employee not found.")


# ---------------------- Search Employee ----------------------
def search_employee():

    emp_id = int(input("Enter Employee ID : "))
    found = False

    for emp in employees:

        if emp[0] == emp_id:

            found = True

            print("\nEmployee Details")
            print("Employee ID :", emp[0])
            print("Name        :", emp[1])
            print("Department  :", emp[2])

            print("Projects    : ", end="")

            for i in range(len(emp[3])):
                if i == len(emp[3]) - 1:
                    print(emp[3][i])
                else:
                    print(emp[3][i], end=", ")

            break

    if found == False:
        print("Employee not found.")


# ---------------------- Multiple Projects ----------------------
def multiple_projects():

    found = False

    print("\nEmployees Working on More Than Two Projects")

    for emp in employees:

        if len(emp[3]) > 2:
            found = True
            print("Name :", emp[1])
            print("Projects :", len(emp[3]))
            print("----------------------------")

    if found == False:
        print("No employee is working on more than two projects.")


# ---------------------- Department Wise Count ----------------------
def department_count():

    if len(employees) == 0:
        print("No Employee Records Found.")
        return

    departments = []
    counts = []

    for emp in employees:

        if emp[2] not in departments:
            departments.append(emp[2])
            counts.append(1)

        else:
            index = departments.index(emp[2])
            counts[index] = counts[index] + 1

    print("\nDepartment Wise Employee Count")

    for i in range(len(departments)):
        print(departments[i], ":", counts[i])


# ---------------------- Main Menu ----------------------

while True:

    print("\n========== Employee Project Management ==========")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Assign New Project")
    print("4. Remove Project")
    print("5. Search Employee")
    print("6. Display Employees Working on Multiple Projects")
    print("7. Display Department-wise Employee Count")
    print("8. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        add_employee()

    elif choice == 2:
        view_employees()

    elif choice == 3:
        assign_project()

    elif choice == 4:
        remove_project()

    elif choice == 5:
        search_employee()

    elif choice == 6:
        multiple_projects()

    elif choice == 7:
        department_count()

    elif choice == 8:
        print("Thank You! Program Closed.")
        break

    else:
        print("Invalid Choice. Please Try Again.")