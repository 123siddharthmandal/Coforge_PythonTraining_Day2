# Astronaut Mission Management System (Tuple + List)

astronauts = []

# ---------------------- Register Astronaut ----------------------
def register_astronaut():

    astronaut_id = int(input("Enter Astronaut ID : "))

    # Check duplicate ID
    for astro in astronauts:
        if astro[0] == astronaut_id:
            print("Astronaut ID already exists.")
            return

    name = input("Enter Astronaut Name : ")
    agency = input("Enter Space Agency : ")

    n = int(input("Enter Number of Missions : "))

    mission_list = []

    for i in range(n):
        mission = input("Enter Mission Name : ")
        mission_list.append(mission)

    astronaut = (astronaut_id, name, agency, mission_list)

    astronauts.append(astronaut)

    print("Astronaut Registered Successfully.")


# ---------------------- View All Astronauts ----------------------
def view_astronauts():

    if len(astronauts) == 0:
        print("No Astronaut Records Found.")
        return

    print("\n----------- Astronaut Details -----------")

    for astro in astronauts:

        print("Astronaut ID :", astro[0])
        print("Name         :", astro[1])
        print("Agency       :", astro[2])

        print("Missions     : ", end="")

        for i in range(len(astro[3])):
            if i == len(astro[3]) - 1:
                print(astro[3][i])
            else:
                print(astro[3][i], end=", ")

        print("-----------------------------------------")


# ---------------------- Assign Mission ----------------------
def assign_mission():

    astronaut_id = int(input("Enter Astronaut ID : "))

    found = False

    for astro in astronauts:

        if astro[0] == astronaut_id:

            found = True

            mission = input("Enter New Mission Name : ")

            if mission in astro[3]:
                print("Mission already assigned.")
            else:
                astro[3].append(mission)
                print("Mission Assigned Successfully.")

            break

    if found == False:
        print("Astronaut not found.")


# ---------------------- Complete Mission ----------------------
def remove_mission():

    astronaut_id = int(input("Enter Astronaut ID : "))

    found = False

    for astro in astronauts:

        if astro[0] == astronaut_id:

            found = True

            mission = input("Enter Mission Name : ")

            if mission in astro[3]:
                astro[3].remove(mission)
                print("Mission Completed and Removed.")
            else:
                print("Mission Not Found.")

            break

    if found == False:
        print("Astronaut not found.")


# ---------------------- Search Astronaut ----------------------
def search_astronaut():

    astronaut_id = int(input("Enter Astronaut ID : "))

    found = False

    for astro in astronauts:

        if astro[0] == astronaut_id:

            found = True

            print("\nAstronaut Details")
            print("Astronaut ID :", astro[0])
            print("Name         :", astro[1])
            print("Agency       :", astro[2])

            print("Missions     : ", end="")

            for i in range(len(astro[3])):
                if i == len(astro[3]) - 1:
                    print(astro[3][i])
                else:
                    print(astro[3][i], end=", ")

            break

    if found == False:
        print("Astronaut not found.")


# ---------------------- Experienced Astronauts ----------------------
def experienced_astronauts():

    found = False

    print("\nExperienced Astronauts")

    for astro in astronauts:

        if len(astro[3]) >= 3:

            found = True

            print("Name :", astro[1])
            print("Agency :", astro[2])
            print("Total Missions :", len(astro[3]))
            print("--------------------------------")

    if found == False:
        print("No experienced astronauts found.")


# ---------------------- Agency Wise Count ----------------------
def agency_count():

    if len(astronauts) == 0:
        print("No Astronaut Records Found.")
        return

    agencies = []
    counts = []

    for astro in astronauts:

        if astro[2] not in agencies:
            agencies.append(astro[2])
            counts.append(1)
        else:
            index = agencies.index(astro[2])
            counts[index] = counts[index] + 1

    print("\nSpace Agency-wise Astronaut Count")

    for i in range(len(agencies)):
        print(agencies[i], ":", counts[i])


# ---------------------- Main Menu ----------------------

while True:

    print("\n========== Astronaut Mission Management System ==========")
    print("1. Register New Astronaut")
    print("2. View All Astronauts")
    print("3. Assign New Mission")
    print("4. Complete (Remove) Mission")
    print("5. Search Astronaut")
    print("6. Display Experienced Astronauts")
    print("7. Display Space Agency-wise Astronaut Count")
    print("8. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        register_astronaut()

    elif choice == 2:
        view_astronauts()

    elif choice == 3:
        assign_mission()

    elif choice == 4:
        remove_mission()

    elif choice == 5:
        search_astronaut()

    elif choice == 6:
        experienced_astronauts()

    elif choice == 7:
        agency_count()

    elif choice == 8:
        print("Thank You! Program Closed.")
        break

    else:
        print("Invalid Choice. Please Try Again.")
        