# Employee Management System Using Dictionary

employee = {}


def add_employee():
    employee["id"] = input("Enter Employee ID: ")
    employee["name"] = input("Enter Employee Name: ")
    employee["department"] = input("Enter Department: ")

    print("Employee Added Successfully.")


def view_employee():
    if len(employee) == 0:
        print("No Employee Found.")
    else:
        print("\nEmployee Details")
        print("ID :", employee["id"])
        print("Name :", employee["name"])
        print("Department :", employee["department"])


def search_employee():
    emp_id = input("Enter Employee ID to Search: ")

    if employee.get("id") == emp_id:
        print("Employee Found")
        print(employee)
    else:
        print("Employee Not Found")


while True:

    print("\n1. Add Employee")
    print("2. View Employee")
    print("3. Search Employee")
    print("4. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_employee()

    elif choice == 2:
        view_employee()

    elif choice == 3:
        search_employee()

    elif choice == 4:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice")