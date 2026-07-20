employees =[]

def add_employee():
    name =input("Enter name of the employee")
    emp_id = int(input("Enter employee id"))
    emp_salary = float(input("Enter salry of the employee"))
    emp_designation = input("Enter designation of the employee")
    employees.append((name, emp_id ,emp_salary , emp_designation))
    print("Employee added successfully.")

def search_employee():
    name = input("enter name of the employee to search")
    if name in employees:
        print("EMployee found")
    else:
        print("Employee not found")

def view_employee():
    if len(employees) == 0:
        print("There are no employees in the list")
    else:
        print("Employee List:")
        for employee in employees:
            print(employee)

while True:

    print("\n----- Employee Management System -----")
    print("1. Add Employee")
    print("2. View Employee")
    print("3. Search Employee")
    print("4. Exit")

    choice = int(input("Enter your Choice: "))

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
        print("Invalid Choice.")
