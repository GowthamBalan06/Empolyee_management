class Employee:

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def get_details(self):
        return {
            "id": self.employee_id,
            "name": self.name,
            "salary": self.salary
        }

    def calculate_annual_salary(self):
        return self.salary * 12


if __name__ == "__main__":

    employee = Employee(101, "Arun", 25000)

    print("Employee Management Application")
    print(employee.get_details())
    print("Annual Salary:", employee.calculate_annual_salary())
