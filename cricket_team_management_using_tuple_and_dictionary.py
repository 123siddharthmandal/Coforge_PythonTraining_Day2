# Cricket Team Management System (Tuple + Dictionary)

players = []

# ---------------------- Register Player ----------------------
def register_player():

    player_id = int(input("Enter Player ID : "))

    # Check duplicate ID
    for player in players:
        if player[0] == player_id:
            print("Player ID already exists.")
            return

    name = input("Enter Player Name : ")
    team = input("Enter Team Name : ")

    matches = int(input("Enter Matches Played : "))
    runs = int(input("Enter Total Runs : "))
    centuries = int(input("Enter Total Centuries : "))
    half_centuries = int(input("Enter Half Centuries : "))

    statistics = {
        "Matches": matches,
        "Runs": runs,
        "Centuries": centuries,
        "HalfCenturies": half_centuries
    }

    player = (player_id, name, team, statistics)

    players.append(player)

    print("Player Registered Successfully.")


# ---------------------- View All Players ----------------------
def view_players():

    if len(players) == 0:
        print("No Player Records Found.")
        return

    print("\n----------- Player Details -----------")

    for player in players:

        print("Player ID      :", player[0])
        print("Player Name    :", player[1])
        print("Team           :", player[2])
        print("Matches        :", player[3]["Matches"])
        print("Runs           :", player[3]["Runs"])
        print("Centuries      :", player[3]["Centuries"])
        print("Half Centuries :", player[3]["HalfCenturies"])
        print("--------------------------------------")


# ---------------------- Update Statistics ----------------------
def update_statistics():

    player_id = int(input("Enter Player ID : "))

    found = False

    for player in players:

        if player[0] == player_id:

            found = True

            print("\n1. Matches")
            print("2. Runs")
            print("3. Centuries")
            print("4. Half Centuries")

            choice = int(input("Enter Your Choice : "))

            if choice == 1:
                value = int(input("Enter New Matches : "))
                player[3]["Matches"] = value

            elif choice == 2:
                value = int(input("Enter New Runs : "))
                player[3]["Runs"] = value

            elif choice == 3:
                value = int(input("Enter New Centuries : "))
                player[3]["Centuries"] = value

            elif choice == 4:
                value = int(input("Enter New Half Centuries : "))
                player[3]["HalfCenturies"] = value

            else:
                print("Invalid Choice.")
                return

            print("Statistics Updated Successfully.")
            break

    if found == False:
        print("Player not found.")


# ---------------------- Search Player ----------------------
def search_player():

    player_id = int(input("Enter Player ID : "))

    found = False

    for player in players:

        if player[0] == player_id:

            found = True

            print("\nPlayer Details")
            print("Player ID      :", player[0])
            print("Player Name    :", player[1])
            print("Team           :", player[2])
            print("Matches        :", player[3]["Matches"])
            print("Runs           :", player[3]["Runs"])
            print("Centuries      :", player[3]["Centuries"])
            print("Half Centuries :", player[3]["HalfCenturies"])

            break

    if found == False:
        print("Player not found.")


# ---------------------- Highest Run Scorer ----------------------
def highest_run_scorer():

    if len(players) == 0:
        print("No Player Records Found.")
        return

    highest = players[0]

    for player in players:

        if player[3]["Runs"] > highest[3]["Runs"]:
            highest = player

    print("\nHighest Run Scorer")
    print("Player Name :", highest[1])
    print("Runs        :", highest[3]["Runs"])


# ---------------------- Players with More Than 10 Centuries ----------------------
def players_centuries():

    found = False

    print("\nPlayers with More Than 10 Centuries")

    for player in players:

        if player[3]["Centuries"] > 10:

            found = True

            print("Player Name :", player[1])
            print("Centuries   :", player[3]["Centuries"])
            print("----------------------------")

    if found == False:
        print("No such players found.")


# ---------------------- Team Wise Count ----------------------
def team_count():

    if len(players) == 0:
        print("No Player Records Found.")
        return

    teams = {}
    
    for player in players:

        team = player[2]

        if team in teams:
            teams[team] = teams[team] + 1
        else:
            teams[team] = 1

    print("\nTeam-wise Player Count")

    for team in teams:
        print(team, ":", teams[team])


# ---------------------- Main Menu ----------------------

while True:

    print("\n========== Cricket Team Management ==========")
    print("1. Register New Player")
    print("2. View All Players")
    print("3. Update Player Statistics")
    print("4. Search Player")
    print("5. Display Highest Run Scorer")
    print("6. Display Players with More Than 10 Centuries")
    print("7. Team-wise Player Count")
    print("8. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        register_player()

    elif choice == 2:
        view_players()

    elif choice == 3:
        update_statistics()

    elif choice == 4:
        search_player()

    elif choice == 5:
        highest_run_scorer()

    elif choice == 6:
        players_centuries()

    elif choice == 7:
        team_count()

    elif choice == 8:
        print("Thank You! Program Closed.")
        break

    else:
        print("Invalid Choice. Please Try Again.")