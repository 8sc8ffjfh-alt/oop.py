import police_station


def main():
    # constructor: creating objects
    employee = police_station.Employee("Ali", 35, "Police Officer", 101)
    criminal = police_station.Criminal("Ahmed", 28, "Theft", 202)
    detainee = police_station.Detainee("Omar", 24, "Investigation", 303)

    # instance methods
    employee.show_employee_info()
    criminal.show_criminal_info()
    detainee.show_detainee_info()
    print("----------------")

    # __str__ (inherited from Person)
    print(employee)
    print("----------------")

    # getter and setter
    print("Job before:", employee.get_job())
    employee.set_job("Police Captain")
    print("Job after:", employee.get_job())

    criminal.set_crime("Robbery")
    print("Crime after:", criminal.get_crime())

    detainee.set_reason("Witness")
    print("Reason after:", detainee.get_reason())
    print("----------------")

    # property with validation
    employee.number = 150
    print("Number:", employee.number)
    employee.number = -5

    # read-only property
    print("Case number:", criminal.case_number)
    try:
        criminal.case_number = 999
    except AttributeError:
        print("Error: case_number is read-only")
    print("----------------")

    # class variable, class method, static method
    print("Total persons:", police_station.Person.get_total_persons())
    print("Is adult:", police_station.Person.is_adult(employee.age))
    print("----------------")

    # intrinsic attributes
    print(police_station.Employee.__name__)
    print(police_station.Employee.__bases__)
    print(employee.__class__)
    print(police_station.Person.__doc__)
    print("----------------")

    # del keyword
    del detainee


main()
