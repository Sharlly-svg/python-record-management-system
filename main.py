import operations

def menu():
    while True:
        print("\n=== Record Management System===")
        print("1. Add record")
        print("2. View records")
        print("3. Exit")

        choice = input("Enter choice")

        if choice == "1":
            operations.add_record()
        elif choice == "2":
            operations.view_records()
        elif choice == "3":
            operations.delete_record()
        elif choice == "4":
            break

            break
        else:
            print("invalid choice")

menu()



