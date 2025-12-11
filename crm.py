import sqlite3

# Connect to database (creates file if it doesn't exist)
conn = sqlite3.connect('crm.db')
cursor = conn.cursor()

# Create tables
cursor.execute('''
    CREATE TABLE IF NOT EXISTS companies (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        industry TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        company_id INTEGER,
        FOREIGN KEY (company_id) REFERENCES companies(id)
    )
''')

conn.commit()


def add_company():
    name = input("Company name: ")
    industry = input("Industry: ")
    cursor.execute("INSERT INTO companies (name, industry) VALUES (?, ?)", (name, industry))
    conn.commit()
    print("✓ Company added!")

def show_companies():
    cursor.execute("SELECT * FROM companies")
    companies = cursor.fetchall()
    print("\n--- COMPANIES ---")
    for company in companies:
        print(f"ID: {company[0]}, Name: {company[1]}, Industry: {company[2]}")

def update_company():
    company_id = input("Company ID to update: ")
    name = input("New name: ")
    industry = input("New industry: ")
    cursor.execute("UPDATE companies SET name=?, industry=? WHERE id=?", (name, industry, company_id))
    conn.commit()
    print("✓ Company updated!")

def delete_company():
    company_id = input("Company ID to delete: ")
    cursor.execute("DELETE FROM companies WHERE id=?", (company_id,))
    conn.commit()
    print("✓ Company deleted!")


def add_employee():
    first_name = input("First name: ")
    last_name = input("Last name: ")
    company_id = input("Company ID (or press enter to skip): ")
    if company_id == "":
        company_id = None
    cursor.execute("INSERT INTO employees (first_name, last_name, company_id) VALUES (?, ?, ?)", 
                   (first_name, last_name, company_id))
    conn.commit()
    print("✓ Employee added!")

def show_employees():
    cursor.execute('''
        SELECT e.id, e.first_name, e.last_name, c.name 
        FROM employees e 
        LEFT JOIN companies c ON e.company_id = c.id
    ''')
    employees = cursor.fetchall()
    print("\n--- EMPLOYEES ---")
    for emp in employees:
        company = emp[3] if emp[3] else "No Company"
        print(f"ID: {emp[0]}, Name: {emp[1]} {emp[2]}, Company: {company}")

def update_employee():
    emp_id = input("Employee ID to update: ")
    first_name = input("New first name: ")
    last_name = input("New last name: ")
    company_id = input("New company ID: ")
    cursor.execute("UPDATE employees SET first_name=?, last_name=?, company_id=? WHERE id=?", 
                   (first_name, last_name, company_id, emp_id))
    conn.commit()
    print("✓ Employee updated!")

def delete_employee():
    emp_id = input("Employee ID to delete: ")
    cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))
    conn.commit()
    print("✓ Employee deleted!")

# ===== MAIN MENU =====

def main():
    while True:
        print("\n=== CRM MENU ===")
        print("1. Add Company")
        print("2. Show Companies")
        print("3. Update Company")
        print("4. Delete Company")
        print("5. Add Employee")
        print("6. Show Employees")
        print("7. Update Employee")
        print("8. Delete Employee")
        print("9. Exit")
        
        choice = input("\nChoice: ")
        
        if choice == '1':
            add_company()
        elif choice == '2':
            show_companies()
        elif choice == '3':
            update_company()
        elif choice == '4':
            delete_company()
        elif choice == '5':
            add_employee()
        elif choice == '6':
            show_employees()
        elif choice == '7':
            update_employee()
        elif choice == '8':
            delete_employee()
        elif choice == '9':
            print("Goodbye!")
            conn.close()
            break
        else:
            print("Invalid choice!")

# Run the program
main()