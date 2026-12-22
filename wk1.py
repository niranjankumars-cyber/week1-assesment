
# TASK 1: PYTHON CORE, OOP AND ERRORS


# Employee data
employees = [
    {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
    {"id": 3, "name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
    {"id": 4, "name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
    {"id": 5, "name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
    {"id": 6, "name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
    {"id": 7, "name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
    {"id": 8, "name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"}
]


# 1. Function using *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))


# 2. Custom exception

class InvalidSalaryError(Exception):
    pass


# 3. Employee class

class Employee:

    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


# 4. Manager class using inheritance

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


# Creating objects

emp1 = Employee("Arun", 30000)
manager1 = Manager("Rahul", 60000, 5)

print("\nEmployee Details:")
print(emp1.get_details())
print("Annual Salary:", emp1.annual_salary())

print("\nManager Details:")
print(manager1.get_details())


# 5. Exception handling using try, except and finally

try:
    emp2 = Employee("Test", -500)

except InvalidSalaryError as e:
    print("\nError:", e)

finally:
    print("Transaction finished")


# 6. List comprehension - salary above 50000

above_50000 = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("\nAbove 50000:", above_50000)


# 7. Map and lambda - add 10% salary raise

salaries = [emp["salary"] for emp in employees]

raised_salaries = list(
    map(lambda salary: salary * 1.10, salaries)
)

print("\nSalaries after 10% raise:", raised_salaries)


# 8. Filter - Chennai employees

chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [emp["name"] for emp in chennai_employees]

print("\nChennai:", chennai_names)


# 9. For loop using continue and break

print("\nLoop demonstration:")

for emp in employees:

    salary = emp["salary"]

    if salary == 0:
        continue

    print(emp["name"], salary)

    if salary > 85000:
        print("Salary above 85000 found. Stopping loop.")
        break
