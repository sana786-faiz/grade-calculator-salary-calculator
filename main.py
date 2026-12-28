 
# ======================================================
# PROJECT: Smart Grade & Salary Tax Calculator
# CREATED BY: Sana Faiz
# DESCRIPTION: A CLI program that calculates grades
#              and salary tax with input validation
#              and formatted reports.
# ======================================================

print("==========================================")
print("   SMART GRADE & SALARY TAX CALCULATOR    ")
print("==========================================")

# ---------- MENU ----------
# User will choose what he wants to calculate.
print("\nChoose an option:")
print("1. Grade Calculator")
print("2. Salary Tax Calculator")

choice = input("Enter 1 or 2: ")

# ---------- PART 1: GRADE CALCULATOR ----------
if choice == "1":
    print("\n--- Grade Calculator ---")

    # Step 1: Take student name.
    name = input("Enter Your Name: ")

    # Step 2: Take marks with validation.
    # Loop will ask again until user enters a correct number.
    while True:
        marks_input = input("Enter Marks (0-100): ")
        # This check allows decimal marks like 89.5 also.
        if marks_input.replace(".", "", 1).isdigit():
            marks = float(marks_input)
            if 0 <= marks <= 100:
                break
            else:
                print("Marks must be between 0 and 100.")
        else:
            print("Please enter only numbers!")

    # Step 3: Decide grade using conditions.
    if marks >= 90:
        grade = "A+"
        status = "Excellent! Pass"
    elif marks >= 80:
        grade = "A"
        status = "Very Good! Pass"
    elif marks >= 70:
        grade = "B"
        status = "Good! Pass"
    elif marks >= 60:
        grade = "C"
        status = "Pass"
    elif marks >= 50:
        grade = "D"
        status = "Pass"
    else:
        grade = "F"
        status = "Fail - Try Again"

    # Step 4: Print formatted grade report.
    print("\n-------------------------")
    print("      GRADE REPORT      ")
    print("-------------------------")
    print(f"Name   : {name}")
    print(f"Marks  : {marks}")
    print(f"Grade  : {grade}")
    print(f"Status : {status}")
    print("-------------------------")

# ---------- PART 2: SALARY TAX CALCULATOR ----------
elif choice == "2":
    print("\n--- Salary Tax Calculator ---")

    # Step 1: Take employee name.
    name = input("Enter Your Name: ")

    # Step 2: Take salary with validation.
    while True:
        salary_input = input("Enter Salary: ")
        if salary_input.replace(".", "", 1).isdigit():
            salary = float(salary_input)
            if salary >= 0:
                break
            else:
                print("Salary cannot be negative!")
        else:
            print("Please enter only numbers!")

    # Step 3: Calculate tax using salary slabs.
    # Slab 1: Up to 50000 = 0% Tax
    # Slab 2: Up to 100000 = 5% Tax
    # Slab 3: Above 100000 = 10% Tax
    if salary <= 50000:
        tax_rate = 0
    elif salary <= 100000:
        tax_rate = 5
    else:
        tax_rate = 10

    tax = salary * tax_rate / 100
    final_salary = salary - tax

    # Step 4: Print formatted salary report.
    print("\n-------------------------")
    print("      SALARY REPORT     ")
    print("-------------------------")
    print(f"Name         : {name}")
    print(f"Salary       : {salary}")
    print(f"Tax Rate     : {tax_rate}%")
    print(f"Tax Amount   : {tax}")
    print(f"Final Salary : {final_salary}")
    print("-------------------------")

# ---------- WRONG CHOICE ----------
else:
    print("Invalid choice! Please enter 1 or 2.")