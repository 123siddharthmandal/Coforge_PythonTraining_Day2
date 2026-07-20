

for employee_id in range(1, 51):


    if employee_id == 37:
        print("Critical termination case encountered.")
        break

    if employee_id % 5 == 0:
        continue


    if employee_id > 20:
        print("Employee ID:", employee_id)