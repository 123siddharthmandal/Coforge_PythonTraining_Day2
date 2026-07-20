transactions = ["SUCCESS", "SUCCESS", "PENDING", "SUCCESS", "CRITICAL_FAILURE", "SUCCESS"]

for i in range(len(transactions)):

    if transactions[i] == "CRITICAL_FAILURE":
        print("Critical Failure Found!")
        print("Processing stopped at index:", i)
        break