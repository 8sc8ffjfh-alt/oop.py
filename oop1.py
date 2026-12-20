from abc import ABC, abstractmethod


class Person(ABC):
    total_persons = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.total_persons += 1

    def __str__(self):
        return f"{self.name} is {self.age}"

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, age={self.age})"

    def __lt__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return self.age < other.age

    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return (
            type(self) is type(other)
            and self.name == other.name
            and self.age == other.age
        )

    @abstractmethod
    def role_summary(self):
        pass

    @classmethod
    def get_total_persons(cls):
        return cls.total_persons

    @staticmethod
    def is_adult(age):
        return age >= 18


class Employee(Person):
    def __init__(self, name, age, job, number):
        super().__init__(name, age)
        self.job = job
        self.number = number

    @property
    def job(self):
        return self.__job

    @job.setter
    def job(self, value):
        if not value or not str(value).strip():
            print("Error: Job cannot be empty!")
        else:
            self.__job = value

    @property
    def number(self):
        return self.__number

    @number.setter
    def number(self, value):
        if value <= 0:
            print("Error in input data! Number must be greater than 0.")
        else:
            self.__number = value

    def role_summary(self):
        return f"Employee: {self.name}, Job: {self.job}, Number: {self.number}"

    def show_employee_info(self):
        print(f"Employee: {self.name}, Age: {self.age}, Job: {self.job}, Number: {self.number}")


class Criminal(Person):
    def __init__(self, name, age, crime, case_number):
        super().__init__(name, age)
        self.crime = crime
        self.__case_number = case_number

    @property
    def crime(self):
        return self.__crime

    @crime.setter
    def crime(self, value):
        if not value or not str(value).strip():
            print("Error: Crime cannot be empty!")
        else:
            self.__crime = value

    @property
    def case_number(self):
        return self.__case_number

    def role_summary(self):
        return f"Criminal: {self.name}, Crime: {self.crime}, Case: {self.case_number}"

    def show_criminal_info(self):
        print(f"Criminal: {self.name}, Age: {self.age}, Crime: {self.crime}, Case Number: {self.case_number}")


class Detainee(Person):
    def __init__(self, name, age, reason, case_number):
        super().__init__(name, age)
        self.reason = reason
        self.case_number = case_number

    @property
    def reason(self):
        return self.__reason

    @reason.setter
    def reason(self, value):
        if not value or not str(value).strip():
            print("Error: Reason cannot be empty!")
        else:
            self.__reason = value

    @property
    def case_number(self):
        return self.__case_number

    @case_number.setter
    def case_number(self, value):
        if value <= 0:
            print("Error in input data! Case number must be greater than 0.")
        else:
            self.__case_number = value

    def role_summary(self):
        return f"Detainee: {self.name}, Reason: {self.reason}, Case: {self.case_number}"

    def show_detainee_info(self):
        print(f"Detainee: {self.name}, Age: {self.age}, Reason: {self.reason}, Case Number: {self.case_number}")


def print_summary(person):
    print(person.role_summary())  
    
