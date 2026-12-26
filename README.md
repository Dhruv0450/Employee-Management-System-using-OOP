# Employee Management System

A menu-driven command-line Python application for managing employee records using object-oriented programming. It uses two classes, one to represent an employee and one to manage the collection of employees, and demonstrates encapsulation through a private salary attribute.

---

## Features

- Add an employee with ID, name, department and salary
- Prevent duplicate employee IDs
- View all employees
- Search an employee by ID
- Update an employee's name, department and salary
- Delete an employee
- Salary statistics: total employees, total salary and average salary
- Input validation for empty fields, non-numeric salary and negative salary

---

## Concepts Practiced

- Classes and objects (`Employee`, `EmployeeManagement`)
- The `__init__` constructor and instance attributes
- Encapsulation: a private attribute (`__salary`) accessed through a getter method (`get_salary()`)
- Object composition: `EmployeeManagement` stores and manages a list of `Employee` objects
- Separation of responsibilities between a data class and a manager class
- Methods with default parameters (`show_message=True`)
- Returning objects or `None` from a search method
- Generator expression with `sum()`
- Exception handling (`try` / `except ValueError`)
- `if __name__ == "__main__":` entry point
- `while True` menu loop with `break`

---

## Class Overview

| Class | Responsibility |
|-------|----------------|
| `Employee` | Holds one employee's details, keeps the salary private, and can display or update itself |
| `EmployeeManagement` | Stores all employees and provides add, view, search, update, delete and statistics operations |

---

## Menu Options

| Choice | Action |
|--------|--------|
| 1 | Add Employee |
| 2 | View Employees |
| 3 | Search Employee |
| 4 | Update Employee |
| 5 | Delete Employee |
| 6 | Salary Statistics |
| 7 | Exit |

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python employee_management.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

No external libraries are required.

---

## Sample Output

**Adding an employee**

```
========== EMPLOYEE MANAGEMENT ==========
1. Add Employee
2. View Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Salary Statistics
7. Exit

Enter your choice: 1

===== ADD EMPLOYEE =====
Enter employee ID: E101
Enter employee name: Rahul Sharma
Enter department: Engineering
Enter salary: 50000
Employee added successfully!
```

**Searching an employee**

```
Enter your choice: 3
Enter employee ID: E101

Employee ID: E101
Name: Rahul Sharma
Department: Engineering
Salary: Rs. 50000.0
```

**Salary statistics**

```
===== SALARY STATISTICS =====
Total employees: 2
Total salary: Rs. 110000.0
Average salary: Rs. 55000.0
```

**Validation messages**

```
Employee ID already exists.
Name and department cannot be empty.
Salary cannot be negative.
Please enter a valid salary.
Employee not found.
```

---

## Known Limitations

- Data is stored in memory only, so all records are lost when the program exits
- Employee IDs are case-sensitive ("E101" and "e101" are different IDs)
- The update option replaces name, department and salary together, so all three must be re-entered

---

## Possible Improvements

- Save and load employees using a JSON or CSV file
- Update only the fields the user chooses
- Add search by name or department
- Show the highest and lowest paid employees
- Add inheritance, for example `Manager` and `Developer` classes that extend `Employee`
- Add sorting and filtering by department or salary
- Build a GUI or web version

---

## Tech

- **Language:** Python 3
- **Paradigm:** Object-oriented programming
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
