sales = {
    "Monday": 5000,
    "Tuesday": 4500,
    "Wednesday": 6000,
    "Thursday": 5500,
    "Friday": 7000,
    "Saturday": 8000,
    "Sunday": 7500
}

total_sales = 0

for day in sales:

    if day == "Saturday" or day == "Sunday":
        continue

    total_sales = total_sales + sales[day]

print("Total Working Day Sales =", total_sales)