# Employee Payroll Management System Using Functions

# Function to get employee details
def get_employee_details():

    employee = {}

    employee["id"] = input("Enter Employee ID: ")
    employee["name"] = input("Enter Employee Name: ")

    employee["basic_salary"] = float(input("Enter Basic Salary: "))
    employee["overtime_hours"] = int(input("Enter Overtime Hours: "))
    employee["leave_days"] = int(input("Enter Leave Days: "))

    return employee


# Function to calculate HRA
def calculate_hra(basic_salary):
    return basic_salary * 0.20


# Function to calculate DA
def calculate_da(basic_salary):
    return basic_salary * 0.10


# Function to calculate overtime payment
def calculate_overtime(overtime_hours):
    return overtime_hours * 500


# Function to calculate leave deduction
def calculate_leave_deduction(leave_days):

    if leave_days <= 2:
        return 0
    else:
        return (leave_days - 2) * 1000


# Function to calculate PF
def calculate_pf(basic_salary):
    return basic_salary * 0.12


# Function to calculate Professional Tax
def calculate_professional_tax(gross_salary):

    if gross_salary <= 30000:
        return 200

    elif gross_salary <= 60000:
        return 500

    else:
        return 1000


# Function to calculate payroll
def calculate_payroll(employee):

    basic = employee["basic_salary"]

    hra = calculate_hra(basic)
    da = calculate_da(basic)
    overtime = calculate_overtime(employee["overtime_hours"])

    gross_salary = basic + hra + da + overtime

    pf = calculate_pf(basic)
    professional_tax = calculate_professional_tax(gross_salary)
    leave_deduction = calculate_leave_deduction(employee["leave_days"])

    total_deduction = pf + professional_tax + leave_deduction

    net_salary = gross_salary - total_deduction

    payroll = {
        "HRA": hra,
        "DA": da,
        "Overtime": overtime,
        "Gross Salary": gross_salary,
        "PF": pf,
        "Professional Tax": professional_tax,
        "Leave Deduction": leave_deduction,
        "Total Deduction": total_deduction,
        "Net Salary": net_salary
    }

    return payroll


# Function to display salary slip
def display_salary_slip(employee, payroll):

    print("\n----------- EMPLOYEE SALARY SLIP -----------")

    print("Employee ID        :", employee["id"])
    print("Employee Name      :", employee["name"])
    print("Basic Salary       :", employee["basic_salary"])

    print("HRA                :", payroll["HRA"])
    print("DA                 :", payroll["DA"])
    print("Overtime Payment   :", payroll["Overtime"])
    print("Gross Salary       :", payroll["Gross Salary"])

    print("PF Deduction       :", payroll["PF"])
    print("Professional Tax   :", payroll["Professional Tax"])
    print("Leave Deduction    :", payroll["Leave Deduction"])

    print("Total Deduction    :", payroll["Total Deduction"])
    print("Net Salary         :", payroll["Net Salary"])

    print("--------------------------------------------")


# Function to calculate annual salary
def calculate_annual_salary(net_salary):
    return net_salary * 12


# Main Program

employee = get_employee_details()

payroll = calculate_payroll(employee)

display_salary_slip(employee, payroll)

annual_salary = calculate_annual_salary(payroll["Net Salary"])

print("Annual Net Salary :", annual_salary)