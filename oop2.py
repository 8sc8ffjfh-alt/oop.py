from police_station import Person, Employee, Criminal, Detainee, print_summary


def show_menu():
    print("\n" + "=" * 45)
    print("       POLICE STATION MENU")
    print("=" * 45)
    print("1. Show Employee Info")
    print("2. Show Criminal Info")
    print("3. Show Detainee Info")
    print("4. Update Employee Job")
    print("5. Update Criminal Crime")
    print("6. Update Detainee Reason / Case Number")
    print("7. Show Total Persons & Adult Check")
    print("8. Polymorphism Summary")
    print("9. Operator Overloading Demo")
    print("0. Exit")
    print("=" * 45)


def main():
    emp = Employee("Ali", 35, "Officer", 101)
    crim = Criminal("Ahmed", 28, "Theft", 202)
    det = Detainee("Omar", 24, "Check", 303)

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            emp.show_employee_info()
        elif choice == "2":
            crim.show_criminal_info()
        elif choice == "3":
            det.show_detainee_info()
        elif choice == "4":
            emp.job = input("Enter new job: ").strip()
            print("Updated job:", emp.job)
        elif choice == "5":
            crim.crime = input("Enter new crime: ").strip()
            print("Updated crime:", crim.crime)
        elif choice == "6":
            det.reason = input("Enter new reason: ").strip()
            try:
                det.case_number = int(input("Enter new case number: ").strip())
            except ValueError:
                print("Error: Enter a valid integer.")
            det.show_detainee_info()
        elif choice == "7":
            print("Total persons:", Person.get_total_persons())
            for p in (emp, crim, det):
                print(p, "| Adult:", Person.is_adult(p.age))
        elif choice == "8":
            for p in (emp, crim, det):
                print_summary(p)
        elif choice == "9":
            print("Age comparison (Ali < Ahmed):", emp < crim)
            print("Equality comparison (Ali == Ahmed):", emp == crim)
            print("Object representation:", repr(emp))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()  
