class Person:
    """Base class: holds the name and age of any person in the police station."""

    total_persons = 0  # class variable (shared by all objects)

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.total_persons += 1

    def __str__(self):
        return self.name + " is " + str(self.age)

    @classmethod
    def get_total_persons(cls):
        return cls.total_persons

    @staticmethod
    def is_adult(age):
        return age >= 18


class Employee(Person):
    """Police station employee."""

    def __init__(self, name, age, job, number):
        super().__init__(name, age)
        self.__job = job
        self.number = number  # goes through the property setter below

    # getter and setter
    def get_job(self):
        return self.__job

    def set_job(self, job):
        self.__job = job

    # @property with validation
    @property
    def number(self):
        return self.__number

    @number.setter
    def number(self, value):
        if value <= 0:
            print("Error in input data!")
        else:
            self.__number = value

    def show_employee_info(self):
        print("Employee:", self.name, self.age,
              self.__job, self.__number)


class Criminal(Person):
    """Criminal with a crime and a case number."""

    def __init__(self, name, age, crime, case_number):
        super().__init__(name, age)
        self.__crime = crime
        self.__case_number = case_number

    def get_crime(self):
        return self.__crime

    def set_crime(self, crime):
        self.__crime = crime

    # read-only property (no setter)
    @property
    def case_number(self):
        return self.__case_number

    def show_criminal_info(self):
        print("Criminal:", self.name, self.age,
              self.__crime, self.__case_number)


class Detainee(Person):
    """Detainee with a reason and a case number."""

    def __init__(self, name, age, reason, case_number):
        super().__init__(name, age)
        self.__reason = reason
        self.__case_number = case_number

    def get_reason(self):
        return self.__reason

    def set_reason(self, reason):
        self.__reason = reason

    def get_case_number(self):
        return self.__case_number

    def set_case_number(self, case_number):
        self.__case_number = case_number

    def show_detainee_info(self):
        print("Detainee:", self.name, self.age,
              self.__reason, self.__case_number)


# --------------------------------------------------
# Three additional points: create objects, display
# their information, and use the class/static methods.
# --------------------------------------------------

# 1. Create objects from the three child classes.
employee1 = Employee("Ahmed", 30, "Officer", 101)
criminal1 = Criminal("Ali", 25, "Theft", 202)
detainee1 = Detainee("Omar", 19, "Investigation", 303)

# 2. Display the information of each object.
employee1.show_employee_info()
criminal1.show_criminal_info()
detainee1.show_detainee_info()

# 3. Display the total number of persons and check adulthood.
print("Total persons:", Person.get_total_persons())
print("Is Ahmed an adult?", Person.is_adult(employee1.age))
