shopping_list = []

while True:
    print("\n----- Shopping List Menu -----")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. View Items")
    print("4. Quit")

    choice = input("Enter your choice: ").lower()

    if choice == "1":
        item = input("Enter item to add: ")
        shopping_list.append(item)
        print(item, "added successfully!")

    elif choice == "2":
        item = input("Enter item to remove: ")

        if item in shopping_list:
            shopping_list.remove(item)
            print(item, "removed successfully!")
        else:
            print("Item not found!")

    elif choice == "3":
        if len(shopping_list) == 0:
            print("Your shopping list is empty.")
        else:
            print("\nYour Shopping List:")
            for item in shopping_list:
                print("-", item)

    elif choice == "4" or choice == "quit":
        print("Exiting shopping list. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")