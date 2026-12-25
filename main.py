
# COLLEGE CANTEEN ORDER QUEUE

# Empty List
orders = []

while True:

    print("\n===== CANTEEN ORDER SYSTEM =====")
    print("1. Add Order")
    print("2. View Orders")
    print("3. Complete Order")
    print("4. Search Order")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # 1. Add Order
    if choice == "1":

        food = input("Enter food name: ").strip()

        if food == "":
            print("Food name cannot be empty!")

        else:
            orders.append(food)
            print("Order added successfully!")

    # 2. View Orders
    elif choice == "2":

        if orders:
            print("Current Orders:")

            for food in orders:
                print(food)

        else:
            print("No orders available!")

    # 3. Complete Order
    elif choice == "3":

        if orders:
            completed = orders.pop(0)
            print("Completed Order:", completed)

        else:
            print("No order to complete!")

    # 4. Search Order
    elif choice == "4":

        food = input("Enter food name to search: ").strip()

        if food in orders:
            print("Order Found!")

        else:
            print("Order Not Found!")

    # 5. Exit
    elif choice == "5":

        print("Thank you!")
        break

    else:
        print("Invalid Choice!")
