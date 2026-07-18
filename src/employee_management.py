import csv
import os

FILE_NAME = "../employees.csv"

def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Department", "Salary"])


def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    age = input("Enter Employee Age: ")
    department = input("Enter Department: ")
    salary = input("Enter Salary: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([emp_id, name, age, department, salary])

    print("\nEmployee Added Successfully!")


    # View Employees
def view_employees():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        print("\n========== Employee List ==========\n")

        for row in reader:
            print("-" * 35)
            print("Employee ID :", row[0])
            print("Name        :", row[1])
            print("Age         :", row[2])
            print("Department  :", row[3])
            print("Salary      :", row[4])


            # Search Employee
def search_employee():
    emp_id = input("Enter Employee ID to Search: ")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        found = False

        for row in reader:
            if row[0] == emp_id:
                print("\nEmployee Found!")
                print("-" * 35)
                print("Employee ID :", row[0])
                print("Name        :", row[1])
                print("Age         :", row[2])
                print("Department  :", row[3])
                print("Salary      :", row[4])

                found = True
                break

        if not found:
            print("\nEmployee Not Found!")



            # Update Employee
def update_employee():
    emp_id = input("Enter Employee ID to Update: ")

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        header = next(reader)
        rows.append(header)

        found = False

        for row in reader:

            if row[0] == emp_id:

                print("\nEmployee Found!")

                row[1] = input("Enter New Name: ")
                row[2] = input("Enter New Age: ")
                row[3] = input("Enter New Department: ")
                row[4] = input("Enter New Salary: ")

                found = True

            rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    if found:
        print("\nEmployee Updated Successfully!")
    else:
        print("\nEmployee Not Found!")




        # Delete Employee
def delete_employee():
    emp_id = input("Enter Employee ID to Delete: ")

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        header = next(reader)
        rows.append(header)

        found = False

        for row in reader:

            if row[0] != emp_id:
                rows.append(row)
            else:
                found = True

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    if found:
        print("\nEmployee Deleted Successfully!")
    else:
        print("\nEmployee Not Found!")





        create_file()

while True:

    print("\n==============================")
    print(" EMPLOYEE MANAGEMENT SYSTEM")
    print("==============================")

    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employees()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        update_employee()

    elif choice == "5":
        delete_employee()

    elif choice == "6":
        print("\nProgram Closed Successfully!")
        break

    else:
        print("\nInvalid Choice!")