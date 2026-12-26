
class Employee:

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def update_details(self, name, department, salary):
        self.name = name
        self.department = department
        self.__salary = salary

    def display_details(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary: Rs.", self.__salary)


class EmployeeManagement:

    def __init__(self):
        self.employees = []

    def add_employee(self):
        print("\n===== ADD EMPLOYEE =====")

        emp_id = input("Enter employee ID: ").strip()

        if not emp_id:
            print("Employee ID cannot be empty.")
            return

        if self.search_by_id(emp_id, show_message=False):
            print("Employee ID already exists.")
            return

        name = input("Enter employee name: ").strip()
        department = input("Enter department: ").strip()

        if not name or not department:
            print("Name and department cannot be empty.")
            return

        try:
            salary = float(input("Enter salary: "))

            if salary < 0:
                print("Salary cannot be negative.")
                return

        except ValueError:
            print("Please enter a valid salary.")
            return

        employee = Employee(emp_id, name, department, salary)

        self.employees.append(employee)

        print("Employee added successfully!")

    def view_employees(self):
        print("\n===== ALL EMPLOYEES =====")

        if not self.employees:
            print("No employees found.")
            return

        for employee in self.employees:
            employee.display_details()

    def search_by_id(self, emp_id, show_message=True):
        for employee in self.employees:
            if employee.emp_id == emp_id:
                if show_message:
                    employee.display_details()
                return employee

        if show_message:
            print("Employee not found.")

        return None

    def update_employee(self):
        print("\n===== UPDATE EMPLOYEE =====")

        emp_id = input("Enter employee ID: ").strip()

        employee = self.search_by_id(emp_id, show_message=False)

        if employee is None:
            print("Employee not found.")
            return

        name = input("Enter new name: ").strip()
        department = input("Enter new department: ").strip()

        if not name or not department:
            print("Name and department cannot be empty.")
            return

        try:
            salary = float(input("Enter new salary: "))

            if salary < 0:
                print("Salary cannot be negative.")
                return

        except ValueError:
            print("Invalid salary.")
            return

        employee.update_details(name, department, salary)

        print("Employee updated successfully!")

    def delete_employee(self):
        print("\n===== DELETE EMPLOYEE =====")

        emp_id = input("Enter employee ID: ").strip()

        employee = self.search_by_id(emp_id, show_message=False)

        if employee is None:
            print("Employee not found.")
            return

        self.employees.remove(employee)

        print("Employee deleted successfully!")

    def salary_statistics(self):
        print("\n===== SALARY STATISTICS =====")

        if not self.employees:
            print("No employee data available.")
            return

        total = sum(
            employee.get_salary()
            for employee in self.employees
        )

        average = total / len(self.employees)

        print("Total employees:", len(self.employees))
        print("Total salary: Rs.", round(total, 2))
        print("Average salary: Rs.", round(average, 2))


def main():

    system = EmployeeManagement()

    while True:

        print("\n========== EMPLOYEE MANAGEMENT ==========")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Salary Statistics")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            system.add_employee()

        elif choice == "2":
            system.view_employees()

        elif choice == "3":
            emp_id = input("Enter employee ID: ").strip()
            system.search_by_id(emp_id)

        elif choice == "4":
            system.update_employee()

        elif choice == "5":
            system.delete_employee()

        elif choice == "6":
            system.salary_statistics()

        elif choice == "7":
            print("Thank you for using Employee Management System!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
