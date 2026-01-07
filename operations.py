def add_record():
    name = input("Enter name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")

    with open("data.txt", "a") as f:
        f.write(f"{name},{age},{course}\n")

    print("Record added successfully!")


def view_records():
    try:
        with open("data.txt", "r") as f:
            records = f.readlines()

        if not records:
            print("No records found.")
            return

        print("\n--- All Records ---")
        for i, record in enumerate(records, start=1):
            name, age, course = record.strip().split(",")
            print(f"{i}. Name: {name}, Age: {age}, Course: {course}")

    except FileNotFoundError:
        print("No records found!")


def delete_record():
    try:
        with open("data.txt", "r") as f:
            records = f.readlines()

        if not records:
            print("No records to delete.")
            return

        print("\n--- Records ---")
        for i, record in enumerate(records, start=1):
            name, age, course = record.strip().split(",")
            print(f"{i}. {name}, {age}, {course}")

        choice = int(input("Enter record number to delete: "))

        if choice < 1 or choice > len(records):
            print("Invalid choice.")
            return

        records.pop(choice - 1)

        with open("data.txt", "w") as f:
            f.writelines(records)

        print("Record deleted successfully!")

    except FileNotFoundError:
        print("No records file found.")
    except ValueError:
        print("Please enter a valid number.")
