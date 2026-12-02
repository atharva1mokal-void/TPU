class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display_info(self):
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)


class EmployeeManagementSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, name: str, emp_id: int, salary: float) -> bool:
        if self.find_employee_by_emp_id(emp_id) is not None:
            raise ValueError(f"Employee with ID {emp_id} already exists.")

        employee = Employee(name, emp_id, salary)
        self.employees.append(employee)
        return True

    def display_all_employees(self):
        for employee in self.employees:
            employee.display_info()

    def find_employee_by_emp_id(self, emp_id):
        for employee in self.employees:
            if employee.emp_id == emp_id:
                return employee
        return None
    def modify_employee_salary(self, emp_id, new_salary):
        for employee in self.employees:
            if employee.emp_id == emp_id:
                employee.salary = new_salary
                return True
        return False


def main():
    system = EmployeeManagementSystem()

    while True:
        print("""
Employee Management System
1. Add Employee
2. Display All Employees
3. Find Employee by Employee ID
4. Modify Employee Salary
5. Exit
""")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
        
            name = input("Enter employee name: ")
            emp_id = int(input("Enter employee ID: "))
            salary = float(input("Enter salary: "))
            system.add_employee(name, emp_id, salary)
        elif choice == "2":
            system.display_all_employees()
        elif choice == "3":
            emp_id = int(input("Enter employee ID: "))
            employee = system.find_employee_by_emp_id(emp_id)
            employee.display_info() if employee else print("Employee not found.")
        elif choice == "4":
            emp_id = int(input("Enter employee ID: "))
            new_salary = float(input("Enter new salary: "))
            if system.modify_employee_salary(emp_id, new_salary):
                print("Employee salary updated successfully.")
            else:
                print("Employee not found or failed to update salary.")
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()