cpu_usage = [45, 60, 72, 89, 96, 80, 50]

for usage in cpu_usage:

    if usage > 95:
        print("Alert! CPU usage crossed 95%")
        print("Current CPU Usage:", usage, "%")
        break