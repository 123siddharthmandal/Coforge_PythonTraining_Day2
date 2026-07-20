# Online Shopping Order Management System
# Part 1

customers = []

# -------------------- Add New Customer --------------------

def add_customer():

    customer_id = int(input("Enter Customer ID : "))

    # Check duplicate ID
    for customer in customers:
        if customer["CustomerId"] == customer_id:
            print("Customer ID already exists.")
            return

    name = input("Enter Customer Name : ")
    city = input("Enter City : ")

    customer = {
        "CustomerId": customer_id,
        "CustomerName": name,
        "City": city,
        "Orders": []
    }

    customers.append(customer)

    print("Customer Added Successfully.")


# -------------------- Add Product Order --------------------

def add_order():

    customer_id = int(input("Enter Customer ID : "))

    found = False

    for customer in customers:

        if customer["CustomerId"] == customer_id:

            found = True

            product_id = int(input("Enter Product ID : "))
            product_name = input("Enter Product Name : ")
            quantity = int(input("Enter Quantity : "))
            price = int(input("Enter Price : "))

            product = {
                "ProductId": product_id,
                "ProductName": product_name,
                "Quantity": quantity,
                "Price": price
            }

            customer["Orders"].append(product)

            print("Product Order Added Successfully.")
            break

    if found == False:
        print("Customer not found.")


# -------------------- View All Customers --------------------

def view_customers():

    if len(customers) == 0:
        print("No Customers Found.")
        return

    print("\n========== Customer Details ==========")

    for customer in customers:

        print("Customer ID   :", customer["CustomerId"])
        print("Customer Name :", customer["CustomerName"])
        print("City          :", customer["City"])

        print("\nOrders")

        if len(customer["Orders"]) == 0:
            print("No Orders")

        else:

            for product in customer["Orders"]:

                print("Product ID   :", product["ProductId"])
                print("Product Name :", product["ProductName"])
                print("Quantity     :", product["Quantity"])
                print("Price        :", product["Price"])
                print()

        print("--------------------------------------")


# -------------------- Search Customer --------------------

def search_customer():

    customer_id = int(input("Enter Customer ID : "))

    found = False

    for customer in customers:

        if customer["CustomerId"] == customer_id:

            found = True

            print("\nCustomer ID   :", customer["CustomerId"])
            print("Customer Name :", customer["CustomerName"])
            print("City          :", customer["City"])

            print("\nOrders")

            if len(customer["Orders"]) == 0:
                print("No Orders")

            else:

                for product in customer["Orders"]:

                    print("Product ID   :", product["ProductId"])
                    print("Product Name :", product["ProductName"])
                    print("Quantity     :", product["Quantity"])
                    print("Price        :", product["Price"])
                    print()

            break

    if found == False:
        print("Customer not found.")


# -------------------- Update Product Quantity --------------------

def update_quantity():

    customer_id = int(input("Enter Customer ID : "))

    found = False

    for customer in customers:

        if customer["CustomerId"] == customer_id:

            found = True

            product_id = int(input("Enter Product ID : "))

            product_found = False

            for product in customer["Orders"]:

                if product["ProductId"] == product_id:

                    product_found = True

                    quantity = int(input("Enter New Quantity : "))

                    product["Quantity"] = quantity

                    print("Quantity Updated Successfully.")
                    break

            if product_found == False:
                print("Product not found.")

            break

    if found == False:
        print("Customer not found.")



# -------------------- Remove Product --------------------

def remove_product():

    customer_id = int(input("Enter Customer ID : "))

    found = False

    for customer in customers:

        if customer["CustomerId"] == customer_id:

            found = True

            product_id = int(input("Enter Product ID : "))

            product_found = False

            for product in customer["Orders"]:

                if product["ProductId"] == product_id:

                    customer["Orders"].remove(product)

                    product_found = True

                    print("Product Removed Successfully.")

                    break

            if product_found == False:
                print("Product not found.")

            break

    if found == False:
        print("Customer not found.")


# -------------------- Calculate Total Order Value --------------------

def total_bill():

    customer_id = int(input("Enter Customer ID : "))

    found = False

    for customer in customers:

        if customer["CustomerId"] == customer_id:

            found = True

            total = 0

            print("\nCustomer :", customer["CustomerName"])
            print()

            if len(customer["Orders"]) == 0:
                print("No Orders")
                return

            for product in customer["Orders"]:

                amount = product["Quantity"] * product["Price"]

                print(product["ProductName"], ":", amount)

                total = total + amount

            print("-------------------------")
            print("Total Bill :", total)

            break

    if found == False:
        print("Customer not found.")


# -------------------- Customer with Maximum Order Value --------------------

def maximum_order_value():

    if len(customers) == 0:

        print("No Customers Found.")
        return

    max_customer = None

    max_amount = 0

    for customer in customers:

        total = 0

        for product in customer["Orders"]:

            total = total + (product["Quantity"] * product["Price"])

        if total > max_amount:

            max_amount = total

            max_customer = customer

    if max_customer != None:

        print("\nCustomer with Maximum Order Value")

        print("Customer Name :", max_customer["CustomerName"])

        print("Total Amount  :", max_amount)


# -------------------- Main Menu --------------------

while True:

    print("\n========== Online Shopping Order Management ==========")

    print("1. Add New Customer")
    print("2. Add Product Order")
    print("3. View All Customers and Orders")
    print("4. Search Customer")
    print("5. Update Product Quantity")
    print("6. Remove Product")
    print("7. Calculate Total Order Value")
    print("8. Display Customer with Maximum Order Value")
    print("9. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:

        add_customer()

    elif choice == 2:

        add_order()

    elif choice == 3:

        view_customers()

    elif choice == 4:

        search_customer()

    elif choice == 5:

        update_quantity()

    elif choice == 6:

        remove_product()

    elif choice == 7:

        total_bill()

    elif choice == 8:

        maximum_order_value()

    elif choice == 9:

        print("Thank You! Program Closed.")

        break

    else:

        print("Invalid Choice. Please Try Again.")